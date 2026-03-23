class BlueOceanException(Exception):
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return self.value


class SourceNotFound(BlueOceanException):
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str.format("{0} isn't source.", self.value)


class TickerNotFound(BlueOceanException):
    def __init__(self, name):
        self.value = name

    def __str__(self):
        return str.format("{0} ticker not found.", self.value)


class FormatDateIncorrectException(BlueOceanException):
    def __init__(self, date):
        self.date = date

    def __str__(self):
        return str.format("Incorrect configured format date:: {0}", self.date)


class ReturnValueAPINasdaqException(BlueOceanException):
    def __init__(self, value):
        self.value = value

    def __str__(self):
        pass


class NotAllowedDataException(BlueOceanException):
    __extra_data = ' Check config.'

    def __init__(self, value):
        self.value = value + self.__extra_data

    def __str__(self):
        pass


class SourceAPIException(BlueOceanException):

    def __init__(self, source, ticker, code, message, description):
        self.source = source
        self.ticker = ticker
        self.code = code
        self.message = message
        self.description = description

    def __str__(self):
        output = 'Source:: {0}'.format(self.source)

        if self.ticker:
            output += ' - Ticker:: {0}'.format(self.ticker)

        output += ' - StatusCode:: {0}'.format(self.code)

        if self.message:
            output += ' - Message:: {0}'.format(self.message)

        if self.description:
            output += ' - Description:: {0}'.format(self.description)

        return output


