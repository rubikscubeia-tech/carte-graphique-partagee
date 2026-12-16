from reservations import Planning

# Propriétaire : carte libre de 22h à minuit et de 0h à 6h, 2h max par travail.
PLANNING = Planning([(22 * 60, 1440), (0, 6 * 60)], duree_max_minutes=120)


def test_reservation_dans_un_creneau():
    ok, _ = PLANNING.reserver(23 * 60, 24 * 60, "personne A", "rendu 3D")
    assert ok


def test_chevauchement_refuse():
    ok, raison = PLANNING.reserver(23 * 60 + 30, 24 * 60, "personne B", "image")
    assert not ok
    print("Chevauchement refusé :", raison)


def test_hors_creneau_refuse():
    ok, raison = PLANNING.reserver(14 * 60, 15 * 60, "personne C", "calcul")
    assert not ok
    print("Hors créneau refusé :", raison)


def test_duree_maximale_respectee():
    ok, raison = PLANNING.reserver(0, 3 * 60, "personne D", "entraînement")
    assert not ok
    print("Trop long refusé :", raison)


def test_libres_apres_reservation():
    libres = PLANNING.libres()
    assert (22 * 60, 23 * 60) in libres
    assert (0, 6 * 60) in libres


def test_annulation_libere_le_creneau():
    planning = Planning([(22 * 60, 1440)], duree_max_minutes=120)
    ok, _ = planning.reserver(23 * 60, 24 * 60, "personne A", "rendu 3D")
    assert ok
    ok, _ = planning.annuler(23 * 60, 24 * 60, "personne B")
    assert not ok  # un autre ne peut pas annuler à sa place
    ok, _ = planning.annuler(23 * 60, 24 * 60, "personne A")
    assert ok
    ok, _ = planning.reserver(23 * 60, 24 * 60, "personne B", "image")
    assert ok  # le créneau libéré peut être repris


if __name__ == "__main__":
    test_reservation_dans_un_creneau()
    test_chevauchement_refuse()
    test_hors_creneau_refuse()
    test_duree_maximale_respectee()
    test_libres_apres_reservation()
    test_annulation_libere_le_creneau()
    print("Tous les tests passent (6/6).")
