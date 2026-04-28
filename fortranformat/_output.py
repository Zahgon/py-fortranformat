import math
from io import StringIO

from ._edit_descriptors import *
from ._exceptions import InvalidFormat
from ._misc import expand_edit_descriptors, has_next_iterator
from . import config


PROC_SIGN_ZERO = config.PROC_SIGN_ZERO
PROC_MIN_FIELD_WIDTH = config.PROC_MIN_FIELD_WIDTH
PROC_DECIMAL_CHAR = config.PROC_DECIMAL_CHAR
G0_NO_BLANKS = config.G0_NO_BLANKS
PROC_NO_LEADING_BLANK = config.PROC_NO_LEADING_BLANK


def output(eds, reversion_eds, values):
    '''
    a function to take a list of valid f77 edit descriptors and respective values
    and output the corresponding string
    '''
    pass


def _compose_nan_string(w, ftype):
    pass


def _compose_inf_string(w, ftype, sign_bit):
    pass


def _compose_float_string(w, e, d, state, val, ftype):
    '''
    Adapted from code in glibfortran which is written in C so is somewhat
    'bit-pushy' in nature. Writes the value to an initial string (buffer)
    and then pulls the subsequent strings from that
    '''
    pass


def _output_float(w, d, e, state, ft, buff, sign_bit, zero_flag, ndigits, edigits):

    # nbefore - number of digits before the decimal point
    # nzero - number of zeros after the decimal point
    # nafter - number of digits after the decimal point
    # nzero_real - number of zeros after the decimal point regardless of the precision

    # Some hacks to change None to -1 (C convention)
    pass


def _calculate_sign(state, negative_flag):
    pass


def _swapchar(s: str, ind: int, newch: int):
    '''
    Helper function to make chars in a string mutableish
    '''
    pass


def _compose_a_string(w, state, val):
    # f77 spec 13.5.11 covers a editing
    pass


def _compose_l_string(w, state, val):
    # f77 spec 13.5.10 covers l editing
    pass


def _compose_i_string(w, m, state, val):
    # f77 spec 13.5.9.1 covers integer editing
    pass


def _get_sign(val, incl_plus):
    pass


def _compose_boz_string(w, m, state, val, ftype):
    pass


def _write_string(record: StringIO, sub_string: str, pos: int):
    '''Function that actually writes the generated strings to a 'stream'''''
    pass


def left_pad(sub_string, width, pad_char):
    # Python 2.3 does not have the character argument to rjust
    pass
