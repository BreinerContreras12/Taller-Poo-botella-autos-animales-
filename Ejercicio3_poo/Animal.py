
class Animal:
    def __init__(self,tipo,nombre,edad,habitat,dieta,tamaño,color):
        self.tipo = tipo
        self.nombre = nombre
        self.edad = edad 
        self.habitat = habitat
        self.dieta = dieta
        self.tamaño = tamaño
        self.color = color

    def moverse(self,nombre):
        self.nombre = nombre
        if self.nombre == "vaca":
            print(f"La {self.nombre} se mueve via terrestre por la {self.habitat}.")
        if self.nombre == "serpiente":
            print(f"La {self.nombre} se arrastra por la {self.habitat}.")
        if self.nombre == "salmon":
            print(f"El {self.nombre} nada por el {self.habitat}.")
        if self.nombre == "azulejo":
            print(f"El {self.nombre} vuela por el {self.habitat}.")
        if self.nombre == "hormiga":
            print(f"La {self.nombre} camina por la {self.habitat}.")

    def comunicacion(self):
        print(f"{self.nombre} se comunica con sonidos o señales.")

    def reproduccion(self):
        print(f"{self.nombre} se reproduce sexualmente.")

    def alimentarse(self):
        print(f"{self.nombre} se alimenta de una dieta {self.dieta}.")

    def instintos(self):
        print(f"{self.nombre} sigue sus instintos naturales para sobrevivir.")

    def imprimir_info(self):
        return (f"-Tipo: {self.tipo} \n-Nombre: {self.nombre} \n-Edad: {self.edad} \n-Habitat: {self.habitat} \n-Dieta: {self.dieta} \n-Tamaño: {self.tamaño} \n-Color: {self.color}")
