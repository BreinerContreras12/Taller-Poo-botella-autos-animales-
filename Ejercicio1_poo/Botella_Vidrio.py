from Botella import Botella

class Botella_vidrio(Botella):
    def __init__(self, material,capacidad, forma, diseño, tapa, grabados):
        super().__init__(material, capacidad, forma, diseño, tapa, grabados)
        ##self.templado = templado

    def contener_liquidos(self):
        material = "vidrio"
        capacidad = 750
        return super().contener_liquidos(material,capacidad)

    def compatibilidad_bebidas(self):
        print("Las botellas de vidrio son ideales para bebidas calientes y frías")

    def reutilizacion(self):
        material = "vidrio"
        return super().reutilizacion(material)

    def descripcion(self):
        tipo = "templado" if self.templado else "no templado"
        print(f"Botella de vidrio {tipo} de {self.capacidad} ml, forma {self.forma} y diseño {self.diseño}.")
