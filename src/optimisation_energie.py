def calcul_regeneration(declivite, vitesse, freinage):
    """
    Calcule l'énergie récupérée par freinage régénératif
    """

    k1, k2, k3 = 0.04, 0.02, 0.1
    max_regeneration = 0.3  # kWh

    energie = k1 * declivite + k2 * vitesse + k3 * freinage
    return round(min(energie, max_regeneration), 2)


def ajuster_couple(style_conduite):
    """
    Ajuste le couple moteur selon le style de conduite
    """
    if style_conduite == "eco":
        return 0.85
    elif style_conduite == "sport":
        return 1.2
    return 1.0
