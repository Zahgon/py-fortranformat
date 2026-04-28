from ._output import output as _output
from ._lexer import lexer as _lexer
from ._parser import parser as _parser


class FortranRecordWriter(object):
    '''
    Generate a writer object for FORTRAN format strings

    Typical use case ...

    >>> header_line = FortranRecordWriter('(A15, A15, A15)')
    >>> header_line.write(['x', 'y', 'z'])
    '              x              y              z'
    >>> line = FortranRecordWriter('(3F15.3)')
    >>> line.write([1.0, 0.0, 0.5])
    '          1.000          0.000          0.500'
    >>> line.write([1.1, 0.1, 0.6])
    '          1.100          0.100          0.600'

    Note: it is best to create a new object for each format, changing the format
    causes the parser to reevaluate the format string which is costly in terms of
    performance
    '''

    def __init__(self, format):
        self._eds = []
        self._rev_eds = []
        self.format = format

    def __eq__(self, other):
        if isinstance(other, FortranRecordWriter):
            return self.format == other.format
        else:
            return object.__eq__(self, other)

    def write(self, values):
        '''
        Pass a list of values corresponding to the FORTRAN format specified
        to generate a string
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
