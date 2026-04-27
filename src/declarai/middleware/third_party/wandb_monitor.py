"""
Wandb Monitor Middleware used to monitor the execution on wandb.
"""
from __future__ import annotations

import importlib
from time import time

from declarai.middleware.base import TaskMiddleware


class WandDBMonitorCreator:
    """
    Creates a WandDBMonitor middleware for a given task.

    Args:
        name (str): The name of the run on wandb
        project (str): The name of the project on wandb
        key (str): The api key for wandb

    Returns:
        (WandDBMonitor): A WandDBMonitor middleware

    Example:
        ```py
        WandDBMonitor = WandDBMonitorCreator(
             name="<task name>",
             project="<project name>",
             key="<decorators-key>",
         )

         @openai.task(middlewares=[WandDBMonitor])
         def generate_a_poem(title: str):
             '''
             Generate a poem based on the given title
             :return: The generated poem
             '''
             return declarai.magic("poem", title)
        ```
    """

    def __new__(cls, name: str, project: str, key: str) -> "WandDBMonitor":  # noqa
        if importlib.util.find_spec("wandb"):
            import wandb
            from wandb.sdk.data_types.trace_tree import Trace

            wandb.login(key=key)
            wandb.init(id=name, name=name, project=project, resume="allow")
        else:
            raise ImportError("wandb is not installed")

        class WandDBMonitor(TaskMiddleware):
            """
            WandDBMonitor middleware.
            """

            _start_time_ms: time = None

            def before(self, _):
                pass

            def after(self, task):
                pass

        return WandDBMonitor
