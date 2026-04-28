import re
from ._edit_descriptors import *
from ._exceptions import InvalidFormat
from ._misc import expand_edit_descriptors
from . import config

WIDTH_OPTIONAL_EDS = [A]
NON_WIDTH_EDS = [BN, BZ, P, SP, SS, S, X, T, TR, TL, Colon, Slash]
FORBIDDEN_EDS = [QuotedString, H]

# Some problems without pre written input vars:
#   Cannot say when reversion conditions are met
#   Cannot determine width of A edit descriptor
#   Cannot determine complex input
#   Cannot determine proper input for G edit descriptors


CONTROL_COMMANDS = {
    "BN": lambda position, ed, record: {'blanks_as_zeros': False},
    "BZ": lambda position, ed, record: {'blanks_as_zeros': True},
    "P": lambda position, ed, record: {'scale': ed.scale},
    "SP": lambda position, ed, record: {'incl_plus': True},
    "SS": lambda position, ed, record: {'incl_plus': False},
    "S": lambda position, ed, record: {'incl_plus': config.PROC_INCL_PLUS},
    "X": lambda position, ed, record: {'position': min(position + ed.num_chars, len(record))},
    "TR": lambda position, ed, record: {'position': min(position + ed.num_chars, len(record))},
    "TL": lambda position, ed, record: {'position': max(position - ed.num_chars, 0)},
    "T": lambda position, ed, record: {'position': max(0, min(ed.num_chars - 1, len(record)))},
}

def input(eds, reversion_eds, records, num_vals=None):

    pass


def _interpret_blanks(substr, state):
    # Save leading blanks
    pass


def _get_substr(w, record, state):
    pass


def read_string(ed, state, record):
    pass


def read_integer(ed, state, record):
    pass


def read_logical(ed, state, record):
    pass


DECIMAL_RE = re.compile(r"^ *\. *$")
MINUS_RE = re.compile(r"^ *- *$")
EXPONENT_RE = re.compile(r"(.*)E[-+]?$")

def read_float(ed, state, record):
    pass
