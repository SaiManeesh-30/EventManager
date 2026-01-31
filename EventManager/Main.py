from EventManager import EventManager
from Module import Module

def is_valid(module_id, max_modules, event_id, max_events):
    return (
        1 <= module_id <= max_modules and
        1 <= event_id <= max_events
    )

def main():
    num_of_events = int(input("Enter number of events: "))
    num_of_modules = int(input("Enter number of modules: "))

    manager = EventManager(num_of_events)

    modules = {}
    for i in range(1, num_of_modules + 1):
        modules[i] = Module(i)

    while True:
        print("\n1. Register Module")
        print("2. Unregister Module")
        print("3. Trigger Event")
        print("4. Exit")

        choice = int(input("Enter choice: "))

        if choice == 1:
            module_id = int(input("Enter module number: "))
            event_id = int(input("Enter event number: "))

            if is_valid(module_id, num_of_modules, event_id, num_of_events):
                manager.register(event_id, modules[module_id])
            else:
                print("Invalid module or event number")

        elif choice == 2:
            module_id = int(input("Enter module number: "))
            event_id = int(input("Enter event number: "))

            if is_valid(module_id, num_of_modules, event_id, num_of_events):
                manager.unregister(event_id, modules[module_id])
            else:
                print("Invalid module or event number")

        elif choice == 3:
            event_id = int(input("Enter event number to trigger: "))

            if 1 <= event_id <= num_of_events:
                manager.trigger_event(event_id)
            else:
                print("Invalid event number")

        elif choice == 4:
            print("Exiting...")
            break

        else:
            print("Invalid option")

if __name__ == "__main__":
    main()
