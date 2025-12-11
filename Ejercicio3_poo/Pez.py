from Animal import Animal

class Pez(Animal):

    def __init__(self, tipo, nombre, edad, habitat, dieta, tamaño, color):
        super().__init__(tipo, nombre, edad, habitat, dieta, tamaño, color)

    def moverse(self):
        nombre = self.nombre
        return super().moverse(nombre)
    
    def sueño(self):
        print(f"El {self.nombre} duerme según su ritmo biológico.")

    def reproduccion(self):
        print(f"El {self.nombre} se reproduce sexualmente.")

    def alimentarse(self):
        print(f"El {self.nombre} se alimenta de una dieta de {self.dieta}.")