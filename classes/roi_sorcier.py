import random
from classes.personnage import Personnage

"""classe fille roi sorcier"""
class RoiSorcier(Personnage):
    def jouer(self, cible):
        attaque = random.choice(list(self._frappes.keys()))
        self.frappe(cible, attaque)
