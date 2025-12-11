from Animal import Animal

class Mamifero(Animal):
    
    def __init__(self, tipo, nombre, edad, habitat, dieta, tamaño, color):
        super().__init__(tipo, nombre, edad, habitat, dieta, tamaño, color)
        

    def moverse(self):
        nombre = self.nombre
        return super().moverse(nombre)

    def interaccion_social(self):
        print(f"La {self.nombre} interactúa con otros animales de su especie.")

    def amamantar(self):
        print(f"La {self.nombre} amamanta a sus crias")
