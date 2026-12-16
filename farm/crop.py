# pylint: disable=too-few-public-methods

""""Base crop module."""

class Crop:
    """Base class for crops."""
    def __init__(self):
        """Initalize graints to zero."""
        self.grains = 0

    def ripe(self):
        """Return True if there are at least 15 graints."""
        return self.grains >= 15
