from Botella import Botella

class Botella_plastica(Botella):
    def __init__(self,material,capacidad,forma,diseño,tapa,grabados):
        super().__init__(material,capacidad,forma,diseño,tapa,grabados)
        ##self.reciclable = reciclable
        
    def contener_liquidos(self):
        material = "plastico"
        capacidad = 500
        return super().contener_liquidos(material,capacidad)

    def compatibilidad_bebidas(self):
        print("Las botellas plasticas no son muy recomendables para bebidas muy calientes")

    def reutilizacion(self):
        material = "plastico"
        return super().reutilizacion(material)

    def descripcion(self):
        tipo = "reciclable" if self.reciclable else "no reciclable"
        print(f"Botella plástica {tipo} de {self.capacidad} ml, forma {self.forma} y diseño {self.diseño}.")