class Base_datos:
    def __init__(self):
        self.lista_auto =[]
    
    def agregar_auto(self, dato_auto):
        self.lista_auto.append(dato_auto)
    
    def extender_lista(self, dato_agregado):
        self.lista_auto.extend(dato_agregado)

    def agregar_auto_por_pos(self,pos,auto):
        self.lista_auto.insert(pos,auto)
    
    def eliminar_dato_lista(self, pos):
        self.lista_auto.pop(pos)
    
    def eliminar_dato(self, tipo_auto):
        for auto in self.lista_auto:
            if auto.tipo == tipo_auto:
                self.lista_auto.remove(auto)
                print("auto eliminado correctamente ")
                return
        print("No se encontró un auto de ese tipo ")
    
    def posicion_dato(self,color_auto):
        for i, auto in enumerate(self.lista_auto):
            if auto.color == color_auto:
                return i
        return -1
        
    def contar_dato(self, combustible):
        contador = 0
        for auto in self.lista_auto:
            if auto.tipo_combustible == combustible:
                contador +=1 
        return contador
    
    def ordenar_lista(self):
        self.lista_auto.sort()
    
    def invertir_orden(self):
        self.lista_auto.reverse()
    
    def imprimir_datos(self):
        i = 1
        for auto in self.lista_auto:
            print("\n--- Auto "+ str(i) +" ---")
            print(f"{auto.imprimir_info()}")
            i += 1