""""Corn crop module."""

from farm.crop import Crop

class Corn(Crop):
    """A corn crop."""

    #def __init__(self):
       #self.grains = 0

    def water(self):
        """Add 10 grains."""
        self.grains += 10

    #def ripe(self):
       # """Return True if there are at least 15 grains."""
        #return self.grains >= 15
