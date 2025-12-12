class RingBuffer:
    def __init__(self, capacity):
        self.capacity = capacity
        self.buffer = []
        self.head = 0
        self.tail = 0
        self.count = 0

    def append(self, item):
        if self.count < self.capacity:
            self.buffer.append(item)
            self.tail = (self.tail + 1) % self.capacity
            self.count += 1
        else:
            self.buffer[self.tail] = item
            self.tail = (self.tail + 1) % self.capacity

    def get(self, index):
        if index < 0 or index >= self.count:
            return None
        return self.buffer[(self.head + index) % self.capacity]

    def __getitem__(self, index):
        return self.get(index)

    def __len__(self):
        return self.count

    def reset(self):
        self.buffer = []
        self.head = 0
        self.tail = 0
        self.count = 0