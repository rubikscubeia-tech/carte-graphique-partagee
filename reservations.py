"""Planning des créneaux d'une carte graphique partagée.

Les heures sont des nombres de minutes depuis minuit (0 à 1440).
Un créneau du propriétaire est (début, fin). Une réservation est acceptée
seulement si elle tient entièrement dans un créneau déclaré, ne chevauche
aucune réservation existante et ne dépasse pas la durée maximale.
"""


class Planning:
    def __init__(self, creneaux, duree_max_minutes):
        if duree_max_minutes <= 0:
            raise ValueError("la durée maximale doit être positive")
        for debut, fin in creneaux:
            if not 0 <= debut < fin <= 1440:
                raise ValueError(f"créneau invalide : {debut}-{fin}")
        self.creneaux = sorted(creneaux)
        self.duree_max = duree_max_minutes
        self.reservations = []  # (début, fin, demandeur, travail)

    def reserver(self, debut, fin, demandeur, travail):
        if not 0 <= debut < fin <= 1440:
            return False, "horaires invalides"
        if fin - debut > self.duree_max:
            return False, "durée supérieure au maximum du propriétaire"
        if not any(d <= debut and fin <= f for d, f in self.creneaux):
            return False, "hors des créneaux déclarés par le propriétaire"
        for d, f, _, _ in self.reservations:
            if debut < f and d < fin:
                return False, "créneau déjà réservé"
        self.reservations.append((debut, fin, demandeur, travail))
        self.reservations.sort()
        return True, "réservation acceptée"

    def annuler(self, debut, fin, demandeur):
        """Annule une réservation du demandeur et libère le créneau."""
        for r in self.reservations:
            if r[0] == debut and r[1] == fin and r[2] == demandeur:
                self.reservations.remove(r)
                return True, "réservation annulée, créneau libéré"
        return False, "aucune réservation de ce demandeur sur ce créneau"

    def libres(self):
        """Morceaux encore libres dans les créneaux déclarés."""
        resultat = []
        for debut, fin in self.creneaux:
            curseur = debut
            for d, f, _, _ in self.reservations:
                if f <= debut or d >= fin:
                    continue
                if d > curseur:
                    resultat.append((curseur, d))
                curseur = max(curseur, f)
            if curseur < fin:
                resultat.append((curseur, fin))
        return resultat
