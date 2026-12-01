from S1E9 import Character


class Baratheon(Character):
    """Representing the Baratheon family."""

    def __init__(self, first_name: str, is_alive: bool = True):
        """Create a Baratheon."""
        super().__init__(first_name, is_alive)
        self.family_name = "Baratheon"
        self.eyes = "brown"
        self.hairs = "dark"

    def __str__(self):
        """Return the family description."""
        return f"Vector: {(self.family_name, self.eyes, self.hairs)}"

    def __repr__(self):
        """Return the family description."""
        return self.__str__()


class Lannister(Character):
    """Representing the Lannister family."""

    def __init__(self, first_name: str, is_alive: bool = True):
        """Create a Lannister."""
        super().__init__(first_name, is_alive)
        self.family_name = "Lannister"
        self.eyes = "blue"
        self.hairs = "light"

    def __str__(self):
        """Return the family description."""
        return f"Vector: {(self.family_name, self.eyes, self.hairs)}"

    def __repr__(self):
        """Return the family description."""
        return self.__str__()

    @classmethod
    def create_lannister(cls, first_name: str, is_alive: bool = True):
        """Create a Lannister without calling the constructor directly."""
        return cls(first_name, is_alive)
