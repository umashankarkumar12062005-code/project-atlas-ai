"""
PROJECT ATLAS AI
Universal Connector Registry
"""

from integrations.base import BaseConnector


class ConnectorRegistry:

    def __init__(self):
        self._connectors = {}

    def register(self, connector):

        if not isinstance(connector, BaseConnector):
            raise TypeError(
                "Connector must inherit BaseConnector"
            )

        info = connector.status()
        name = info.get(
            "name", connector.__class__.__name__
        ).lower()

        if name in self._connectors:
            raise ValueError(
                f"Connector already registered: {name}"
            )

        self._connectors[name] = connector

        return {
            "success": True,
            "registered": name
        }

    def get(self, name):
        return self._connectors.get(name.lower())

    def list_connectors(self):

        return {
            name: connector.status()
            for name, connector in self._connectors.items()
        }

    def unregister(self, name):

        name = name.lower()

        if name not in self._connectors:
            return False

        connector = self._connectors.pop(name)
        connector.disconnect()

        return True

    def execute(self, name, task):

        connector = self.get(name)

        if connector is None:
            raise ValueError(
                f"Connector not found: {name}"
            )

        return connector.execute(task)