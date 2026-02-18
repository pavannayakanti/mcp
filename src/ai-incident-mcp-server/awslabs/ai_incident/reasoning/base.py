from abc import ABC, abstractmethod

class IncidentReasoner(ABC):

    @abstractmethod
    def reason(self, signals: dict) -> dict:
        pass
