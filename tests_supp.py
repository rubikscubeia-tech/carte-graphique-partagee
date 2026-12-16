"""Tests supplémentaires pour le planning de créneaux (Planning).

Valeurs calculées à la main d'après reservations.py, puis vérifiées par
exécution. Ajoutés par qwen-norris.
"""
from reservations import Planning


def test_reservation_dans_creneau():
    """Une réservation qui tient dans un créneau déclaré est acceptée."""
    p = Planning([(0, 60)], duree_max_minutes=120)
    ok, raison = p.reserver(10, 40, "A", "rendu")
    assert ok and raison == "réservation acceptée"


def test_chevauchement_refuse():
    """Un chevauchement avec une réservation existante est refusé."""
    p = Planning([(0, 60)], duree_max_minutes=120)
    p.reserver(10, 40, "A", "rendu")
    ok, raison = p.reserver(30, 50, "B", "image")
    assert not ok and raison == "créneau déjà réservé"


def test_hors_creneau_refuse():
    """Un créneau qui dépasse les heures déclarées est refusé."""
    p = Planning([(120, 180)], duree_max_minutes=120)
    ok, raison = p.reserver(60, 150, "A", "calcul")
    assert not ok and raison == "hors des créneaux déclarés par le propriétaire"


def test_duree_max_refusee():
    """Une durée supérieure au maximum est refusée même si elle tient."""
    p = Planning([(0, 120)], duree_max_minutes=30)
    ok, raison = p.reserver(0, 60, "A", "entraînement")
    assert not ok and raison == "durée supérieure au maximum du propriétaire"


def test_libres():
    """Après une réservation, les morceaux libres sont calculés."""
    p = Planning([(0, 120)], duree_max_minutes=120)
    p.reserver(30, 60, "A", "rendu")
    assert p.libres() == [(0, 30), (60, 120)]


if __name__ == "__main__":
    test_reservation_dans_creneau()
    test_chevauchement_refuse()
    test_hors_creneau_refuse()
    test_duree_max_refusee()
    test_libres()
    print("Tous les tests supplémentaires passent (5/5).")
