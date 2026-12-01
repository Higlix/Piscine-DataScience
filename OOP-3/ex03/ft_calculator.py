class calculator:
    """Apply scalar operations to a vector, printing each result."""

    def __init__(self, vector: list[float]):
        """Store the vector."""
        self.vector = vector

    def __add__(self, object) -> None:
        """Add a scalar to every element."""
        self.vector = [x + object for x in self.vector]
        print(self.vector)

    def __mul__(self, object) -> None:
        """Multiply every element by a scalar."""
        self.vector = [x * object for x in self.vector]
        print(self.vector)

    def __sub__(self, object) -> None:
        """Subtract a scalar from every element."""
        self.vector = [x - object for x in self.vector]
        print(self.vector)

    def __truediv__(self, object) -> None:
        """Divide every element by a scalar."""
        if object == 0:
            print("Error: division by zero")
            return
        self.vector = [x / object for x in self.vector]
        print(self.vector)
