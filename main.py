from classes.magicien import Magicien
from classes.roi_sorcier import RoiSorcier
from utils.colors import RED, GREEN, RESET

# --- Création des personnages ---
Magicien = Magicien("Magicien", {
    "Lumière sacrée": (15, 3),
    "Éclair divin": (25, 6)
})

RoiSorcier = RoiSorcier("RoiSorcier", {
    "Lame maudite": (18, 4),
    "Souffle noir": (22, 5)
})

# --- Combat ---
tour = 1
while Magicien.degats < Magicien.vie and RoiSorcier.degats < RoiSorcier.vie:
    print(f"\n{GREEN}=== TOUR {tour} ==={RESET}\n")

    Magicien.jouer(RoiSorcier)
    if RoiSorcier.degats >= RoiSorcier.vie:
        break

    RoiSorcier.jouer(Magicien)
    tour += 1

print(f"{RED}💀 Fin du combat !{RESET}")

if Magicien.degats >= Magicien.vie:
    print(f"{RED}🏆 Vainqueur : RoiSorcier !{RESET}")
else:
    print(f"{GREEN}🏆 Vainqueur : Magicien !{RESET}")
