
"""
ATLAS AI - Universal Connector Base
"""

from abc import ABC, abstractmethod
from datetime import datetime, timezone


class BaseConnector(ABC):

    def __init__(self, name):
        self.name = name
        self.connected = False

    @abstractmethod
    def connect(self):
        pass

    @abstractmethod
    def execute(self, action, **kwargs):
        pass

    def disconnect(self):
        self.connected = False
        return {
            "success": True,
            "connector": self.name,
            "status": "disconnected"
        }

    def get_status(self):
        return {
            "connector": self.name,
            "connected": self.connected,
            "checked_at": datetime.now(
                timezone.utc
            ).isoformat()
        }
