import pandas
# ToDo:: Add logging. Replace logging for print.
from blackbox.ticker import Ticker
from blackbox.sources.tools.exceptions import BlueOceanException
from blackbox.chart import Chart
from lagoon.models.base import insert_batch
from lagoon.models.tickers.tickers_ignored import TickerIgnored
from scripts.performance import performance_accumulated
from apps.performance.config import LIST, LIST_GENERAL

from apps.performance.subscript import search_tickers_by_source

from lagoon.constants import SOURCE_BINANCE


def execute():
    for item_performance in LIST:
        if not item_performance['active']:
            continue

        print(item_performance['description'])

        dataframe = pandas.DataFrame()

        input_search = item_performance['input']['search']
        input_date = item_performance['input']['search']['date']
        id_type_asset = item_performance['input']['search']['type_asset']
        id_source = item_performance['input']['search']['source']
        output_plot = item_performance['output']['plot']
        input_list: list = item_performance['input']['list']
        ignore_tickers_with_errors = False # if ignore_tickers_with_errors

        if not input_list:
            ignore_tickers_with_errors = True
            input_list = search_tickers_by_source(input_search)

        print('tickers to process::', len(input_list))
        print([item['ticker'] for item in input_list])

        list_new_tickers_ignored = []

        first_date_dataframe = None

        for item in input_list:
            ticker_name = item['ticker']
            try:
                # Check names with '_x' and '_y'
                ticker = Ticker(ticker_name, id_source)
                optionals = item.get('optionals', None)
                ticker_serie = ticker.get_closing_data(dates=input_date, optionals=optionals)

                if dataframe.empty:
                    dataframe = ticker_serie
                    first_date_dataframe = dataframe.first_valid_index()
                    continue

                if id_source == SOURCE_BINANCE and first_date_dataframe != ticker_serie.first_valid_index():
                    continue

                dataframe = pandas.merge(left=dataframe, right=ticker_serie, how='inner', right_index=True,
                                         left_index=True)

            except BlueOceanException as boe:
                # print(ticker_name, boe.value)
                list_new_tickers_ignored.append(TickerIgnored(ticker=ticker_name,
                                                              id_source=id_source,
                                                              id_type=id_type_asset,
                                                              description=str(boe)))
            except Exception as m:
                # print(ticker_name, m)
                list_new_tickers_ignored.append(TickerIgnored(ticker=ticker_name,
                                                              id_source=id_source,
                                                              id_type=id_type_asset,
                                                              description=str(m)))

        if list_new_tickers_ignored and ignore_tickers_with_errors:
            try:
                print('New tickers with errors for ignored::', len(list_new_tickers_ignored))
                insert_batch(list_new_tickers_ignored)
            except Exception as ex:
                print(ex)

        if not dataframe.empty:
            dataframe = performance_accumulated(dataframe, item_performance['output']['top'])

            chart = Chart(output_plot['title'])
            chart.add_plot(dataframe, input_list)
            chart.save(output_plot['name_to_save'])
