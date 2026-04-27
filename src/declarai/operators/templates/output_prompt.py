"""
The logic for constructing the output prompt.
These methods accept all "return" related properties of the python function and build a string
output prompt from them.
"""
from typing import Optional


def compile_output_schema_template(
    return_name: str, return_type: str, return_doc: str, structured_template: str
) -> str:
    pass


def compile_unstructured_template(return_type: str, return_docstring: str) -> str:
    """
    Compiles the output prompt for unstructured output but where still a return type is expected (for example int, float).
    Args:
        return_type: the type of the return value
        return_docstring: the description of the return value

    Returns:

    """
    pass


def compile_output_prompt(
    str_schema: str,
    return_type: str,
    return_docstring: str,
    return_magic: str = None,
    structured: Optional[bool] = True,
    structured_template: Optional[str] = None,
) -> str:
    """
    Compiles the output prompt for given function properties.
    Args:
        str_schema: tbd
        return_type: tbd
        return_docstring: tbd
        return_magic: tbd
        structured: tbd
        structured_template: tbd

    Returns:

    """
    pass
