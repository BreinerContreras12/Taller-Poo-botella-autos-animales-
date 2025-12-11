from Auto import Auto

class Auto_deportivo(Auto):
    
    def __init__(self, tipo, color, num_puertas, capacidad_pasajeros, tipo_combustible):
        super().__init__(tipo, color, num_puertas, capacidad_pasajeros, tipo_combustible)
        
    def arranque(self):
        modelo = "Audi"
        return super().arranque(modelo)
    
    def sistema_direccion(self):
        print(f"Dirección de precisión deportiva con modo de conducción ajustable.")

    def tipo_seguridad(self):
        print(f"Seguridad reforzada con jaula antivuelco y frenos cerámicos de alto rendimiento.")

    def climatizacion(self):
        print(f"Climatización automática de doble zona con control de temperatura deportiva.")

    def extras(self):
        print(f"Suspension ajustable, control de traccion, launch control y hasta 7 cambios para maxima conduccion deportiva")

    


