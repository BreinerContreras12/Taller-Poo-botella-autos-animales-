from Animal import Animal

class Insecto(Animal):

    def __init__(self, tipo, nombre, edad, habitat, dieta, tamaño, color):
        super().__init__(tipo, nombre, edad, habitat, dieta, tamaño, color)

    def moverse(self):
        nombre = self.nombre
        return super().moverse(nombre)
    
    def metamorfosis(self):
        print(f"La {self.nombre} cambia de larva a adulto")

    def descanso(self):
        print(f"La {self.nombre} descansa para recuperar energía.")

    def comunicacion(self):
        print(f"La {self.nombre} se comunica con sonidos o señales.")