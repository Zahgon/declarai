from time import time
from typing import Any, Callable, Dict

from rich.progress import Progress
from rich.table import Table

from declarai import Declarai


def evaluate_single_task_scenario(
    scenario_name: str,
    scenario: Callable,
    scenario_kwargs: Dict[str, Any],
    models: Dict[str, Declarai],
    table: Table,
):
    pass


def evaluate_sequence_task_scenario(
    scenario_name: str,
    scenario: Callable,
    scenario_kwargs: Dict[str, Any],
    models: Dict[str, Declarai],
    table: Table,
):
    pass
