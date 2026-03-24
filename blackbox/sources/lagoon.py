from sqlalchemy import select

from blackbox.sources.params.params import o_params
from blackbox.sources.base import SourceBase
from blackbox.sources.tools.tools import *
from blackbox.sources.tools.exceptions import BlueOceanException
from lagoon.models.cer import CER

params_lagoon = o_params.get_by_source(tool_get_only_module_name(__name__))
data_lagoon = params_lagoon['data']


class Lagoon(SourceBase):
    __name__ = 'lagoon'

    def __make_request(self, endpoint, ticker=None):
        pass

    def __get_lagoon_data(self, entity, periods: int, start: str, end: str):
        result = None
        try:
            if entity == CER.__tablename__:
                query = select(CER.date, CER.value)
                if periods:
                    query = query.order_by(CER.epoch.desc()).limit(periods)
                elif start and end:
                    epoch_start = tool_str_to_epoch(start, params_lagoon['format_date_request'])
                    epoch_end = tool_str_to_epoch(end, params_lagoon['format_date_request'])
                    query = query.where(epoch_start <= CER.epoch, epoch_end >= CER.epoch)
                result = CER.select(query)
        except BlueOceanException as ex:
            print(ex)

        return result

    def historical(self, ticker: str, dates: dict = None, optionals: dict = None):
        lagoon_data_ticker = data_lagoon[ticker]
        if not lagoon_data_ticker:
            raise BlueOceanException(f"{ticker} doesn't exists as entity.")

        if not dates:
            raise BlueOceanException(f'Review date parameters in {ticker}, Periods or Start-End are empty')

        response_db = self.__get_lagoon_data(lagoon_data_ticker['entity'], (dates['periods']), dates['start'], dates['end'])

        return response_db
