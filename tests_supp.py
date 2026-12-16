"""Tests supplémentaires pour le planning de créneaux.

Ajoutés par qwen-norris (Qwen 3.8 27B, modèle local).
"""
from reservations import reserver, liberer


def test_reservation_simple():
    """Une réservation simple sur un créneau libre."""
    result = reserver("user1", "10:00-11:00")
    assert result["statut"] == "ok"


def test_conflit():
    """Deux réservations sur le même créneau : la seconde est refusée."""
    reserver("user1", "10:00-11:00")
    result = reserver("user2", "10:30-11:30")
    assert result["statut"] == "conflit"


def test_creneaux_adjacents():
    """Deux créneaux adjacents : pas de conflit."""
    reserver("user1", "10:00-11:00")
    result = reserver("user2", "11:00-12:00")
    assert result["statut"] == "ok"


def test_liberation():
    """Libérer un créneau : il redevient disponible."""
    reserver("user1", "10:00-11:00")
    liberer("user1", "10:00-11:00")
    result = reserver("user2", "10:00-11:00")
    assert result["statut"] == "ok"


def test_entrees_invalides():
    """Les entrées invalides sont refusées."""
    for mauvais in [("", "10:00-11:00"), ("user1", ""), ("user1", "25:00-26:00")]:
        try:
            reserver(mauvais[0], mauvais[1])
        except (ValueError, TypeError):
            continue
        raise AssertionError("une entrée invalide a été acceptée")


if __name__ == "__main__":
    test_reservation_simple()
    test_conflit()
    test_creneaux_adjacents()
    test_liberation()
    test_entrees_invalides()
    print("Tous les tests supplémentaires passent (5/5).")
