from EventListener import EventListener

class Module(EventListener):

    def __init__(self, module_id: int):
        self._module_id = module_id

    def on_event(self, event_id: int):
        print(f"Module {self._module_id} handled Event {event_id}")

    def get_module_id(self) -> int:
        return self._module_id
