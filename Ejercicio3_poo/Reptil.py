from Animal import Animal

class Reptil(Animal):

    def __init__(self, tipo, nombre, edad, habitat, dieta, tamaño, color):
        super().__init__(tipo, nombre, edad, habitat, dieta, tamaño, color)

    def moverse(self):
        nombre = self.nombre
        return super().moverse(nombre)
    
    def adaptacion(self):
        print(f"La {self.nombre} se adapta a su entorno {self.habitat}.")

    def cambiar_piel(self):
        print(f"La {self.nombre} muda de piel periodicamente")

    def alimentarse(self):
        print(f"La {self.nombre} se alimenta de una dieta de {self.dieta}.")