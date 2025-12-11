from Animal import Animal

class Ave(Animal):

    def __init__(self, tipo, nombre, edad, habitat, dieta, tamaño, color):
        super().__init__(tipo, nombre, edad, habitat, dieta, tamaño, color)
        

    def moverse(self):
        nombre = self.nombre
        return super().moverse(nombre)
    
    def cantar(self):
        print(f"El {self.nombre} puede hacer un cantico")

    def instintos(self):
        print(f"El {self.nombre} sigue sus instintos naturales para sobrevivir.")

    def comunicacion(self):
        print(f"El {self.nombre} se comunica con sonidos o señales.")