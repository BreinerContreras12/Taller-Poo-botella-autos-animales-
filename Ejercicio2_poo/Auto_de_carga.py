from Auto import Auto

class Auto_de_carga(Auto):

    def __init__(self, tipo, color, num_puertas, capacidad_pasajeros, tipo_combustible):
        super().__init__(tipo, color, num_puertas, capacidad_pasajeros, tipo_combustible)

    def aceleracion(self):
        print(f"El {self.tipo} acelera gradualmente debido a su carga pesada.")

    def tipo_seguridad(self):
        print(f"El {self.tipo} posee sistema de frenos de aire y control de carga.")

    def sistema_ventanas(self):
        print(f"Ventanas manuales para reducir mantenimiento.")