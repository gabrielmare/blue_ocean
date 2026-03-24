import pandas

from blackbox.ticker import Ticker
from blackbox.chart import Chart
#from scripts.performance import performance_accumulated
from scripts.relative_stregth import relative_strength
from config import LIST_RELATIVE_STRENGTH


def execute():
    for r_item in LIST_RELATIVE_STRENGTH:
        dataframe_tickers = pandas.DataFrame()
        r_dates = r_item['search_date']

        # Get and proccess benchmark's data.
        obj_ticker = Ticker(r_item['benchmark']['name'], r_item['benchmark']['source'])
        optionals = r_item['benchmark'].get('optionals', None)
        serie_benchmark = obj_ticker.get_closing_data(dates=r_dates, optionals=optionals)
        # performance_benchmark = performance_accumulated(serie_benchmark)

        # Get and proccess ticker's data
        for r_ticker in r_item['tickers']:
            obj_ticker = Ticker(r_ticker['name'], r_ticker['source'])
            optionals = r_ticker.get('optionals', None)
            obj_ticker_serie = obj_ticker.get_closing_data(dates=r_dates, optionals=optionals)

            if dataframe_tickers.empty:
                dataframe_tickers = obj_ticker_serie
                continue

            dataframe_tickers = pandas.merge(left=dataframe_tickers, right=obj_ticker_serie, how='inner', right_index=True, left_index=True)

        dataframe = relative_strength(serie_benchmark, dataframe_tickers)

        chart = Chart(r_item['plot']['title'])
        chart.add_plot(dataframe)
        # ToDo:: Agregar como subtitulo del grafico el benchmark, osea contra que comparamos.
        chart.save(r_item['plot']['name_to_save'])
