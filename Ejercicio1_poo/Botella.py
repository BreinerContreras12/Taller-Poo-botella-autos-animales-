
class Botella:

    def __init__(self,material,capacidad,forma,diseño,tapa,grabados):
        self.material = material
        self.capacidad = capacidad
        self.forma = forma
        self.diseño = diseño
        self.tapa = tapa
        self.grabados = grabados

    def contener_liquidos(self,material,capacidad):
        self.material = material
        self.capacidad = capacidad
        print(f"La botella de {self.material} puede contener liquidos de hasta {self.capacidad} ml")

    def facilitar_vertido(self):
        print("La botella esta diseñada para un vertido comodo")

    def cierre_hermetico(self):
        print("La tapa asegura un cierre hermetico para evitar derrames")

    def transporte(self):
        print("La botella es facil de transportar gracias a su forma ergonomica")

    def compatibilidad_bebidas(self):
        print("Esta botella es compatible con bebidas calientes y frias")

    def reutilizacion(self,material):
        self.material = material
        if self.material == "vidrio":
         print(f"Las botellas de {self.material} son bastante reutilizables ")
        else:
            print(f"Las botella de plastico son poco reutilizables")

    def Transparencia(self):
        print("Esta botella tiene un nivel de transparencia del 98%")

    def imprimir_info(self):
        return (f"-Material: {self.material} \n-Capacidad: {self.capacidad} \n-Forma: {self.forma} \n-Diseño: {self.diseño} \n-Tapa: {self.tapa} \n-Grabados: {self.grabados}")