import pandas

from blackbox.ticker import Ticker
from blackbox.chart import Chart
from scripts.ratio import ratio
from config import LIST_RATIOS

# tickers_name = ['GD30', 'AL30']
# # start_date = '1930-09-11'
# # end_date = '2022-09-21'
# dates = {'start': '', 'end': '', 'periods': 200}


def execute():
    for r_item in LIST_RATIOS:
        if not r_item['active']:
            continue

        input_date = r_item['input']['search']['date']
        input_list = r_item['input']['list']
        output_plot = r_item['output']['plot']
        output_indicators_avg = r_item['output']['indicators']['average']

        dataframe = pandas.DataFrame()

        for r_ticker in input_list:
            obj_ticker = Ticker(r_ticker['name'], r_ticker['source'])
            optionals = r_ticker.get('optionals', None)

            obj_ticker_serie = obj_ticker.get_closing_data(dates=input_date, optionals=optionals)

            if dataframe.empty:
                dataframe = obj_ticker_serie
                continue

            dataframe = pandas.merge(left=dataframe, right=obj_ticker_serie, how='inner', right_index=True, left_index=True)

        dataframe = ratio(dataframe, add_averange=output_indicators_avg)

        chart = Chart(output_plot['title'])
        chart.add_plot(dataframe, input_list)
        chart.save(output_plot['name_to_save'])
