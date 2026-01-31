from abc import ABC, abstractmethod

class EventListener(ABC):

    @abstractmethod
    def on_event(self, event_id: int):
        pass

    @abstractmethod
    def get_module_id(self) -> int:
        pass
