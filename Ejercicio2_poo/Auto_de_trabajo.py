from Auto import Auto

class Auto_de_trabajo(Auto):

    def __init__(self, tipo, color, num_puertas, capacidad_pasajeros, tipo_combustible):
        super().__init__(tipo, color, num_puertas, capacidad_pasajeros, tipo_combustible)
    
    def tipo_seguridad(self):
        print(f"El {self.tipo} cuenta con barras antivuelco y control de estabilidad")

    def climatizacion(self):
        print(f"El {self.tipo} cuenta con aire acondicionado basico para jornadas laborales")

    def Capacidad_max(self):
        print(f"La capacidad maxima de {self.tipo} es de {self.capacidad_pasajeros}")

    def luces(self):
        luces = "Led"
        return super().luces(luces)

    