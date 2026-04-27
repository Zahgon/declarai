import re

from declarai.python_parser.docstring_parsers.types import BaseDocStringParser
from declarai.python_parser.types import (
    DocstringFreeform,
    DocstringParams,
    DocstringReturn,
)

reST_PARAM_KEY: str = ":param"
reST_RETURN_KEY: str = ":return"
reST_FREEFORM_REGEX = rf"(?s)(.*?)(?=\n{reST_PARAM_KEY}|\n{reST_RETURN_KEY}|$)"
reST_PARAMS_REGEX = (
    rf"(?s)({reST_PARAM_KEY} .*?: .*?)(?=\n{reST_PARAM_KEY}|\n{reST_RETURN_KEY}|$)"
)
reST_RETURN_REGEX = rf"(?s)({reST_RETURN_KEY}: .*?)($)"


class ReSTDocstringParser(BaseDocStringParser):
    """
    As recommended by (PEP 287)[https://peps.python.org/pep-0287/],
    the recommended docstring format is the reStructuredText format (shortform - reST).
    """

    def __init__(self, docstring: str):
        self.docstring = docstring

    @property
    def freeform(self) -> DocstringFreeform:
        pass

    @property
    def params(self) -> DocstringParams:
        pass

    @property
    def returns(self) -> DocstringReturn:
        pass
