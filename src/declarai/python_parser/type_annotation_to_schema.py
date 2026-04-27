import json
import typing
from typing import Any, Dict, Optional

import jsonref
from pydantic import schema_json_of
from pydantic.main import ModelMetaclass


def resolve_pydantic_schema_recursive(schema_def: Dict[str, Any]) -> Any:
    pass


def resolve_to_json_schema(type_: Any) -> Dict:
    pass


def schema_to_string_for_prompt(schema: str) -> str:
    pass


def type_annotation_to_str_schema(type_) -> Optional[str]:
    """
    This method accepts arbitrary types defined in the return annotation of a functions.
    Then creates a string representation of the annotation schema to be passed to the model.
    """
    pass
