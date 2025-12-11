
class Auto:

    def __init__(self,tipo,color,num_puertas,capacidad_pasajeros,tipo_combustible):
        self.tipo = tipo
        self.color = color
        self.num_puertas = num_puertas
        self.capacidad_pasajeros = capacidad_pasajeros
        self.tipo_combustible = tipo_combustible

    def arranque(self,modelo):
        self.modelo = modelo
        if self.modelo == "Audi":
         print(f"El {self.tipo} {self.modelo} tiene un arranque de 100km/h en 3.2 segundos")
        else:
            print(f"El {self.tipo} tiene un arranque progresivo")

    def apagado(self):
        print("el auto esta apagado")

    def climatizacion(self):
        print("El auto cuenta con buen aire acondicionado")

    def luces(self,luces):
        self.luces = luces
        print(f"Las luces son de tipo {self.luces}")

    def sistema_direccion():
        print("El sistema de direccion es hidraulica")

    def tipo_seguridad():
        print("Cuenta con airbags para el conductor y pasajero")

    def imprimir_info(self):
        return (f"-Tipo: {self.tipo} \n-Color: {self.color} \n-Numero de puertas: {self.num_puertas} \n-Capacidad de pasajeros: {self.capacidad_pasajeros} \n-Tipo de combustible: {self.tipo_combustible}")