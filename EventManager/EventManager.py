class EventManager:

    def __init__(self, num_of_events: int):
        self.event_listeners = {}

        for i in range(1, num_of_events + 1):
            self.event_listeners[i] = []

    def register(self, event_id: int, event_listener):
        if event_id not in self.event_listeners:
            print(f"Event {event_id} not present")
            return

        self.event_listeners[event_id].append(event_listener)
        print(
            f"Module {event_listener.get_module_id()} registered for the Event {event_id}"
        )

    def unregister(self, event_id: int, event_listener):
        if event_id not in self.event_listeners:
            print(f"Event {event_id} not present")
            return

        listeners = self.event_listeners[event_id]

        if event_listener in listeners:
            listeners.remove(event_listener)
            print(
                f"Module {event_listener.get_module_id()} unregistered the Event {event_id}"
            )
        else:
            print(
                f"Module {event_listener.get_module_id()} was not registered for the event {event_id}"
            )

    def trigger_event(self, event_id: int):
        print(f"Event {event_id} is triggered")

        if event_id not in self.event_listeners:
            print("Event is not present")
            return

        listeners = self.event_listeners[event_id]

        if not listeners:
            print(f"No modules were registered for the Event {event_id}")
            return

        for listener in listeners:
            listener.on_event(event_id)
