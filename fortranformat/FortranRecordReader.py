from ._input import input as _input
from ._parser import parser as _parser
from ._lexer import lexer as _lexer


class FortranRecordReader(object):
    '''
    Generate a reader object for FORTRAN format strings

    Typical use case ...

    >>> header_line = FortranRecordReader('(A15, A15, A15)')
    >>> header_line.read('              x              y              z')
    ['              x', '              y', '              z']
    >>> line = FortranRecordReader('(3F15.3)')
    >>> line.read('          1.000          0.000          0.500')
    [1.0, 0.0, 0.5]
    >>> line.read('          1.100          0.100          0.600')
    [1.1, 0.1, 0.6]

    Note: it is best to create a new object for each format, changing the format
    causes the parser to reevaluate the format string which is costly in terms of
    performance
    '''

    def __init__(self, format):
        self.format = format
        self._eds = []
        self._rev_eds = []
        self._parse_format()

    def __eq__(self, other):
        if isinstance(other, FortranRecordReader):
            return self.format == other.format
        else:
            return object.__eq__(self, other)

    def match(self, record):
        pass

    def read(self, record):
        '''
        Pass a string representing a FORTRAN record to obtain the relevant
        values
        '''
        pass

    def get_format(self):
        pass

    def set_format(self, format):
        pass
    format = property(get_format, set_format)

    def _parse_format(self):
        pass


if __name__ == '__main__':
    import doctest
    doctest.testmod()
