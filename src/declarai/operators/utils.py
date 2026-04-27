import jinja2


def can_be_jinja(string: str) -> bool:
    """
    Checks if a string can be compiled using the jinja2 template engine.
    """
    pass


def format_prompt_msg(_string: str, **kwargs) -> str:
    """
    Formats a string using the jinja2 template engine if possible, otherwise uses the python string format.
    Args:
        _string: The string to format
        **kwargs: The kwargs to pass to the template

    Returns: The formatted string
    """
    pass
