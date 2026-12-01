from S1E7 import Baratheon, Lannister


class King(Baratheon, Lannister):
    """A false king: a Baratheon by name, a Lannister by blood."""

    def __init__(self, first_name: str, is_alive: bool = True):
        """Create a King (MRO: King, Baratheon, Lannister, Character)."""
        super().__init__(first_name, is_alive)

    def get_eyes(self):
        """Return the eyes colour."""
        return vars(self)["eyes"]

    def set_eyes(self, eyes: str):
        """Set the eyes colour."""
        vars(self)["eyes"] = eyes

    def get_hairs(self):
        """Return the hairs colour."""
        return vars(self)["hairs"]

    def set_hairs(self, hairs: str):
        """Set the hairs colour."""
        vars(self)["hairs"] = hairs

    # storing in vars(self) keeps 'eyes'/'hairs' visible in __dict__
    eyes = property(get_eyes, set_eyes)
    hairs = property(get_hairs, set_hairs)
