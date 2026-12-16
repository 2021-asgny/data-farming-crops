"""Rice crop module."""
from farm.crop import Crop
class Rice(Crop):
    """A rice crop."""

    #def __init__(self):
        #self.grains = 0

    def water(self):
        """Add 5 grains."""
        self.grains += 5

    #def ripe(self):
       # """Return True if there are at least 15 grains."""
        #return self.grains >= 15

    def transplant(self):
        """Add 10 grains."""
        self.grains += 10
