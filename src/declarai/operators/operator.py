"""
Operator is a class that is used to wrap the compilation of prompts and the singular execution of the LLM.
"""
from abc import abstractmethod
from typing import Any, Dict, Optional, TypeVar, Union, Iterator, List
from logging import getLogger
from declarai.operators import Message, MessageRole
from declarai.operators.llm import LLM, LLMParamsType, LLMResponse
from declarai.operators.templates import (
    compile_output_prompt,
    StructuredOutputChatPrompt,
)
from declarai.operators.utils import format_prompt_msg
from declarai.python_parser.parser import PythonParser

CompiledTemplate = TypeVar("CompiledTemplate")

logger = getLogger("Operator")


class BaseOperator:
    """
    Operator is a class that is used to wrap the compilation of prompts and the singular execution of the LLM.
    Args:
        llm: The LLM to use for the operator
        parsed (PythonParser): The parsed object that is used to compile the prompts
        llm_params: The parameters to pass to the LLM
        streaming: Whether to use streaming or not
        kwargs: Enables passing of additional parameters to the operator
    Attributes:
        llm (LLM): The LLM to use for the operator
        parsed (PythonParser): The parsed object that is used to compile the prompts
        llm_params (LLMParamsType): The parameters that were passed during initialization of the operator

    Methods:
        compile: Compiles the prompts using the parsed object and returns the compiled prompts
        predict: Executes the LLM with the compiled prompts and the llm_params
        parse_output: Parses the output of the LLM

    """

    def __init__(
        self,
        llm: LLM,
        parsed: PythonParser,
        llm_params: LLMParamsType = None,
        streaming: bool = None,
        **kwargs: Dict,
    ):
        self.llm = llm
        self.parsed = parsed
        self.llm_params = llm_params or {}
        self._call_streaming = streaming

    @property
    def streaming(self) -> bool:
        """
        Returns whether the operator is streaming or not
        Returns:

        """
        pass

    @abstractmethod
    def compile_template(self) -> CompiledTemplate:
        ...

    def compile(self, **kwargs) -> CompiledTemplate:
        """
        Implements the compile method of the BaseOperator class.
        Args:
            **kwargs:

        Returns:
            Dict[str, List[Message]]: A dictionary containing a list of messages.

        """
        pass

    # Should add validate that llm params are valid part of the llm (attach llmparams on base operator?)
    def predict(
        self, *, llm_params: Optional[LLMParamsType] = None, **kwargs: object
    ) -> Union[LLMResponse, Iterator[LLMResponse]]:
        """
        Executes prediction using the LLM.
        It first compiles the prompts using the `compile` method, and then executes the LLM with the compiled prompts and the llm_params.
        Args:
            llm_params: The parameters that are passed during runtime. If provided, they will override the ones provided during initialization.
            **kwargs: The keyword arguments to pass to the `compile` method. Used to format the prompts placeholders.

        Returns:
            The response from the LLM
        """
        pass

    def parse_output(self, output: str) -> Any:
        """
        Parses the raw output from the LLM into the desired format that was set in the parsed object.
        Args:
            output: llm string output

        Returns:
            Any parsed output
        """
        pass


class BaseChatOperator(BaseOperator):
    """
    Base class for chat operators.
    It extends the `BaseOperator` class and adds additional attributes that are used for chat operators.
    See `BaseOperator` for more information.

    Args:
        system: The system message that is used for the chat
        greeting: The greeting message that is used for the chat.
        kwargs: Enables passing all the required parameters for `BaseOperator`

    Attributes:
        system (str): The system message that is used for the chat
        greeting (str): The greeting message that is used for the chat.
        parsed_send_func (PythonParser): The parsed object that is used to compile the send function.
    """

    def __init__(
        self,
        system: Optional[str] = None,
        greeting: Optional[str] = None,
        parsed: PythonParser = None,
        streaming: bool = None,
        **kwargs,
    ):
        super().__init__(parsed=parsed, streaming=streaming, **kwargs)
        self.system = system or self.parsed.docstring_freeform
        self.greeting = greeting or getattr(self.parsed.decorated, "greeting", None)
        self.parsed_send_func = (
            PythonParser(self.parsed.decorated.send)
            if getattr(self.parsed.decorated, "send", None)
            else None
        )

    def _compile_output_prompt(self, template) -> str:
        pass

    def compile_template(self) -> Message:
        """
        Compiles the system prompt.
        Returns: The compiled system message
        """
        pass

    def compile(self, messages: List[Message], **kwargs) -> CompiledTemplate:
        pass
