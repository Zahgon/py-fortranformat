from ._lexer import Token
from ._edit_descriptors import *
from ._exceptions import InvalidFormat
from . import config

def parser(tokens, version=None):
    # Parse the full edit descriptors
    pass

def _parse_tokens(tokens, reversion=False, version=None):
    # Remove outer parens is there are any
    pass


# Functions that group the tokens into sets

def _expand_parens(tokens):
    pass


def _split_on_commas(tokens):
    pass


def _split_on_ed9(token_sets):
    '''Splits on :'''
    pass


def _split_on_ed10(token_sets):
    '''Splits on /'''
    pass


def _split_on_ed8(token_sets):
    '''Splits on ED8 (i.e. P edit descriptors)'''
    pass

# Function to extract only the tokens for the reversion of control

def _get_reversion_tokens(tokens):
    pass

# The functions that read particular edit descriptors sequences

def _read_quoted_string(tokens):
    # Of form X only
    pass

def _read_ed1(tokens):
    # Of form X only
    pass

def _read_ed2(tokens):
    # Of form nX only
    pass

def _read_ed3(tokens):
    # Of form Xn only
    pass

def _read_ed4(tokens):
    # Of form X or Xn
    pass

def _read_ed5(tokens):
    # Of form Xn.m only
    pass

def _read_ed6(tokens):
    # Of form Xn or Xn.m
    pass

def _read_ed7(tokens):
    # Of form Xn.m or Xn.mEe
    pass

def _read_ed8(tokens):
    # Of form kX only, where k is a signed integer, may omit comma if followed
    # by Type 5 or 7 edit descriptor
    pass

def _read_ed9(tokens):
    # Of form X only, may omit comma either side
    pass

def _read_ed10(tokens):
    # Of form X only, may omit following comma and leading comma if no repeat
    pass


# Functions that pre-process the token list

def _remove_outer_parens(tokens):
    # Finally, remove outer parens is there are any
    pass


# Run some tests if run as a script

#if __name__ == '__main__':
#    import doctest
#    import os
#    from _lexer import lexer
#    globs = {'lexer' : lexer, 'parser' : parser}
#    # Need to normalize whitespace since pasting into VIM converts tabs to
#    # spaces
#    doctest.testfile(os.path.join('tests', 'parser_test.txt'), \
#        globs=globs, optionflags=doctest.NORMALIZE_WHITESPACE)
