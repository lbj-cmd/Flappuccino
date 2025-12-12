class EventBus:
    _instance = None
    _listeners = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def subscribe(self, event_name, callback):
        if event_name not in self._listeners:
            self._listeners[event_name] = []
        self._listeners[event_name].append(callback)

    def unsubscribe(self, event_name, callback):
        if event_name in self._listeners:
            self._listeners[event_name].remove(callback)

    def publish(self, event_name, **kwargs):
        if event_name in self._listeners:
            for callback in self._listeners[event_name]:
                callback(**kwargs)

# Global event bus instance
event_bus = EventBus()