def calcul_consommation(distance, type_trajet, trafic, temperature):
    """
    Calcule la consommation énergétique du véhicule électrique
    """

    consommation_base = {
        "urbain": 0.18,
        "autoroute": 0.20,
        "montagne": 0.25
    }

    facteur_trafic = {
        "fluide": 1.0,
        "moyen": 1.1,
        "dense": 1.25
    }

    facteur_temperature = 1 + abs(20 - temperature) * 0.01

    energie = (
        distance
        * consommation_base[type_trajet]
        * facteur_trafic[trafic]
        * facteur_temperature
    )

    return round(energie, 2)
