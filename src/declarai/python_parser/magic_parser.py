import ast
import textwrap


class Magic:
    def __init__(
        self,
        return_name: str = None,
        task_desc: str = "",
        input_desc: dict = {},
        output_desc: str = "",
    ):
        self.return_name = return_name
        self.task_desc = task_desc
        self.input_desc = input_desc
        self.output_desc = output_desc


def extract_magic_args(code) -> Magic:
    # Parse the code into an abstract syntax tree
    pass
