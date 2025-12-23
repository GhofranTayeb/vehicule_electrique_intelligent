class Batterie:
    def __init__(self):
        self.capacite = 60       # kWh
        self.soc = 0.8           # 80 %
        self.temperature = 25   # °C

    def consommer(self, energie):
        self.soc -= energie / self.capacite
        if self.soc < 0:
            self.soc = 0

    def regenerer(self, energie):
        self.soc += energie / self.capacite
        if self.soc > 1:
            self.soc = 1

    def autonomie_restante(self, consommation_moyenne):
        return (self.soc * self.capacite) / consommation_moyenne
