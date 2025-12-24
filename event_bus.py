class EventBus:
    _instance = None
    _events = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(EventBus, cls).__new__(cls)
            cls._events = {}
        return cls._instance

    def subscribe(self, event_type, callback):
        if event_type not in self._events:
            self._events[event_type] = []
        self._events[event_type].append(callback)

    def publish(self, event_type, data=None):
        if event_type in self._events:
            for callback in self._events[event_type]:
                if data is not None:
                    callback(data)
                else:
                    callback()

    def unsubscribe(self, event_type, callback):
        if event_type in self._events:
            self._events[event_type].remove(callback)
            if not self._events[event_type]:
                del self._events[event_type]