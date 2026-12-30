
"""
PROJECT ATLAS AI
Universal Connector Registry
"""

from integrations.base import BaseConnector


class ConnectorRegistry:

    def __init__(self):
        self._connectors = {}

    def register(self, connector: BaseConnector):

        if not isinstance(connector, BaseConnector):
            raise TypeError(
                "Connector must inherit BaseConnector"
            )

        name = connector.name.lower()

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
            name: connector.get_status()
            for name, connector
            in self._connectors.items()
        }

    def unregister(self, name):

        name = name.lower()

        if name not in self._connectors:
            return False

        del self._connectors[name]
        return True
