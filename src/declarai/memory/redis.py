"""
This module contains the RedisMessageHistory class, which is used to store chat message history in a Redis database.
"""

import json
import logging
from typing import List, Optional

from ..operators import Message
from .base import BaseChatMessageHistory

logger = logging.getLogger(__name__)

DEFAULT_TABLE_NAME = "message_store"
"""A table name for the Redis database."""
DEFAULT_URL = "redis://localhost:6379/0"
"""A URL for the Redis database."""


class RedisMessageHistory(BaseChatMessageHistory):
    """
    Chat message history that stores history in a Redis database.

    Args:
        session_id: Arbitrary key that is used to store the messages for a single chat session.
        url: URL to connect to the Redis server.
        key_prefix: Prefix for the Redis key.
        ttl: Time-to-live for the message records.
    """

    def __init__(
        self,
        session_id: str,
        url: str = DEFAULT_URL,
        key_prefix: str = f"{DEFAULT_TABLE_NAME}:",
        ttl: Optional[int] = None,
    ):
        super().__init__()
        try:
            import redis  # pylint: disable=import-outside-toplevel
        except ImportError:
            raise ImportError(
                "Could not import redis python package. "
                "Please install it with `pip install redis`."
            )

        self.redis_client = redis.StrictRedis.from_url(url)
        self.session_id = session_id
        self.key_prefix = key_prefix
        self.ttl = ttl

    @property
    def key(self) -> str:
        """Construct the record key to use"""
        pass

    @property
    def history(self) -> List[Message]:
        """Retrieve the messages from Redis"""
        pass

    def add_message(self, message: Message) -> None:
        """Append the message to the record in Redis"""
        pass

    def clear(self) -> None:
        """Clear session memory from Redis"""
        pass
