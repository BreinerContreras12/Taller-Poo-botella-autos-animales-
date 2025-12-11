
class Base_datos:
    def __init__(self):
        self.lista_animal =[]
    
    def agregar_animal(self, dato_animal):
        self.lista_animal.append(dato_animal)
    
    def extender_lista(self, dato_agregado):
        self.lista_animal.extend(dato_agregado)

    def agregar_animal_por_pos(self,pos,animal):
        self.lista_animal.insert(pos,animal)
    
    def eliminar_dato_lista(self, pos):
        self.lista_animal.pop(pos)
    
    def eliminar_dato(self, tipo_animal):
        for animal in self.lista_animal:
            if animal.tipo == tipo_animal:
                self.lista_animal.remove(animal)
                print("Animal eliminado correctamente ")
                return
        print("No se encontró un animal de ese tipo ")
    
    def posicion_dato(self,color_animal):
        for i, animal in enumerate(self.lista_animal):
            if animal.color == color_animal:
                return i
        return -1
        
    def contar_dato(self, tamaño_contar):
        contador = 0
        for animal in self.lista_animal:
            if animal.tamaño == tamaño_contar:
                contador +=1 
        return contador
    
    def ordenar_lista(self):
        self.lista_animal.sort()
    
    def invertir_orden(self):
        self.lista_animal.reverse()
    
    def imprimir_datos(self):
        i = 1
        for animal in self.lista_animal:
            print("\n--- Animal "+ str(i) +" ---")
            print(f"{animal.imprimir_info()}")
            i += 1