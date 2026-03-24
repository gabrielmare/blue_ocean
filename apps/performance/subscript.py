from blackbox.sources import SOURCES, Binance, Nasdaq
from lagoon.constants import *
from lagoon.models.tickers.tickers_ignored import TickerIgnored
from blackbox.sources.tools.exceptions import SourceNotFound


def filter_custom_binance(list_data: list, filters: dict) -> list:
    return_list, ticker_list, tickers_ignored = [], [], []
    concatenate_to_name = filters['concatenate_to_name'] if filters['concatenate_to_name'] else ' '
    remove_names_with = filters['remove_names_with']
    func_price = filters['func_price']
    include_tickers_ignored = filters['include_tickers_ignored']

    # Get all tickers ignored from Lagoon.
    if include_tickers_ignored:
        tickers_ignored = TickerIgnored.select_by_source(id_source=SOURCE_BINANCE)

    for item in list_data:

        ticker, close = item['ticker'], item['close']
        ticker_concatenated = ticker + concatenate_to_name

        # Validate not add tickers duplicated
        if ticker_concatenated in ticker_list:
            continue

        # Validate not add tickers excluded
        if include_tickers_ignored and ticker_concatenated in tickers_ignored:
            continue

        # Validate if ticker name contain words/characters not requirements
        if remove_names_with:
            flag_contains = False
            for word in remove_names_with:
                if word in ticker:
                    flag_contains = True
                    break
            if flag_contains:
                continue

        if func_price and not func_price(close):
            continue

        item['ticker'] = ticker_concatenated
        return_list.append(item)
        ticker_list.append(item['ticker'])

    return return_list


def filter_custom_nasdaq(list_data: list, filters: dict) -> list:
    return_list = []
    tickers_ignored = []
    f_func_price = filters['func_price']
    f_number_tickets_to_process = filters['take_first']
    f_include_tickers_ignored = filters['include_tickers_ignored']
    f_min_market_cap = filters['min_market_cap']
    f_min_volume = filters['min_volume']
    number_ignored = 0

    # Get all tickers ignored from Lagoon.
    if f_include_tickers_ignored:
        tickers_ignored = TickerIgnored.select_by_source(id_source=SOURCE_NASDAQ)

    for item in list_data:

        ticker, close, market_cap, volume = item['ticker'], item['close'], item['capitalization'], item['volume']

        if f_min_volume and volume <= f_min_volume:
            continue

        if f_min_market_cap and market_cap <= f_min_market_cap:
            continue

        if f_include_tickers_ignored and ticker in tickers_ignored:
            number_ignored = + 1
            continue

        if f_func_price and not f_func_price(close):
            continue

        if f_number_tickets_to_process and f_number_tickets_to_process > 0:
            f_number_tickets_to_process -= 1
            if f_number_tickets_to_process == 0:
                break

        if not item['name']:
            item['name'] = ticker

        return_list.append(item)

    print('Tickers ignored::', number_ignored)

    return return_list


def search_tickers_by_source(input_search: dict) -> list:
    id_source, type_asset = input_search['source'], input_search.get('type_asset', None)
    type_asset_name = NAMES[type_asset] if type_asset in NAMES.keys() else ''

    if id_source not in SOURCES.keys():
        raise SourceNotFound(id_source)

    list_info_tickers: list = SOURCES[id_source].list(type_asset_name)

    if list_info_tickers and input_search['filter']:

        if id_source == SOURCE_BINANCE:
            list_info_tickers = filter_custom_binance(list_info_tickers, input_search['filter'])

        if id_source == SOURCE_NASDAQ:
            list_info_tickers = filter_custom_nasdaq(list_info_tickers, input_search['filter'])

    return list_info_tickers
