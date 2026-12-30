from core.ai_brain import AIBrain


class AtlasAgent:
    def __init__(self):
        self.name = "ATLAS AI"
        self.brain = AIBrain()

    def status(self):
        return {
            "agent": self.name,
            "brain": self.brain.status()
        }

    def think(self, task):
        return self.brain.ask(
            task,
            system=(
                "You are ATLAS AI, an advanced autonomous "
                "assistant. Analyze tasks carefully, respond "
                "accurately, and never claim an action was "
                "completed unless it actually was."
            )
        )


if __name__ == "__main__":
    atlas = AtlasAgent()

    print("=== ATLAS AI ===")
    print(atlas.status())

    task = input("Enter your task: ")

    try:
        print("\nATLAS:", atlas.think(task))
    except Exception as error:
        print("\nATLAS:", error)
from integrations.registry import ConnectorRegistry
from integrations.web_connector import WebConnector

class AtlasAgent:
    def __init__(self):
        self.name = "ATLAS AI"
        self.brain = AIBrain()

        self.registry = ConnectorRegistry()
        self.web = WebConnector()
        self.registry.register(self.web)

class AtlasAgent:
    def __init__(self):
        self.name = "ATLAS AI"
        self.brain = AIBrain()

        self.registry = ConnectorRegistry()
        self.web = WebConnector()
        self.registry.register(self.web)