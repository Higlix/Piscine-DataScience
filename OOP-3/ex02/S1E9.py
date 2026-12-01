from abc import ABC, abstractmethod


class Character(ABC):
    """Abstract base for any character of the story."""

    @abstractmethod
    def __init__(self, first_name: str, is_alive: bool = True):
        """Set the character's first name and health state."""
        self.first_name = first_name
        self.is_alive = is_alive

    def die(self):
        """Pass the character from alive to dead."""
        self.is_alive = False


class Stark(Character):
    """Representing the Stark family."""

    def __init__(self, first_name: str, is_alive: bool = True):
        """Create a Stark."""
        super().__init__(first_name, is_alive)
