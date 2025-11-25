from abc import ABC, abstractmethod
import random
from utils.colors import RED, GREEN, CYAN, YELLOW, RESET

"""declaration des personnages"""
class Personnage(ABC):
    def __init__(self, nom, frappes):
        self._nom = nom
        self._vie = 100
        self._frappes = frappes  
        self._experience = 0
        self._degats = 0

    tour = None  # public

    """ -------- Getters / Setters -------- """
    @property
    def nom(self):
        return self._nom

    @property
    def vie(self):
        return self._vie

    @vie.setter
    def vie(self, v):
        if v >= 0:
            self._vie = v

    @property
    def degats(self):
        return self._degats

    @property
    def experience(self):
        return self._experience

    @experience.setter
    def experience(self, xp):
        if xp >= 0:
            self._experience = xp

    # -------- Méthodes --------
    def esquive(self):
        return random.random() < 0.30  # 30% chance

    def frappe(self, cible, attaque):
        force, xp_gain = self._frappes[attaque]
        print(f"{YELLOW}{self._nom} lance '{attaque}' !{RESET}")

        if cible.esquive():
            print(f"{CYAN}💨 {cible.nom} esquive !{RESET}")
        else:
            cible.recoit_degat(self, force)
            self._experience += xp_gain

    def recoit_degat(self, adversaire, force):
        total = force + adversaire.experience
        self._degats += total
        print(f"{RED}⚔ {self._nom} reçoit {total} dégâts !{RESET}")
        print(
            f"❤️ Vie restante: {self._vie - self._degats} | "
            f"⭐ Exp: {self._experience}\n"
        )

    @abstractmethod
    def jouer(self, cible):
        pass
