class Jar:
    def __init__(self, capacity=12):
        self.capacity = capacity
        self.size = 0

    def __str__(self):
        return "🍪" * self.size

    def deposit(self, n):
        if n + self._size > self.capacity:
            raise ValueError("Trying to deposit more than the capacity")
        self._size += n

    def withdraw(self, n):
        if n > self._size:
            raise ValueError("Cannot withdraw more than the size")
        self._size -= n

    @property
    def capacity(self):
        return self._capacity

    @capacity.setter
    def capacity(self, capacity):
        if capacity < 0:
            raise ValueError("Capacity cannot be negative")
        self._capacity = capacity

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, size):
        self._size = size


def main():
    jar = Jar(5)
    print(jar.capacity)
    jar.deposit(4)
    print(jar)
    jar.withdraw(2)


if __name__ == "__main__":
    main()