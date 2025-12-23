from src.simulation_trajet import calcul_consommation
from src.gestion_batterie import Batterie
from src.optimisation_energie import calcul_regeneration

def test_consommation_positive():
    assert calcul_consommation(50, "urbain", "moyen", 20) > 0

def test_batterie_soc_diminue():
    b = Batterie()
    b.consommer(10)
    assert b.soc < 0.8

def test_regeneration_limitee():
    energie = calcul_regeneration(10, 120, 1)
    assert energie <= 0.3
