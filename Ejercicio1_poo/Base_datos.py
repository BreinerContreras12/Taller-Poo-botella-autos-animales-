class Base_datos:
    def __init__(self):
        self.lista_botella =[]
    
    def agregar_botella(self, dato_botella):
        self.lista_botella.append(dato_botella)
    
    def extender_lista(self, dato_agregado):
        self.lista_botella.extend(dato_agregado)

    def agregar_botella_por_pos(self,pos,botella):
        self.lista_botella.insert(pos,botella)
    
    def eliminar_dato_lista(self, pos):
        self.lista_botella.pop(pos)
    
    def eliminar_dato(self, tipo_botella):
        for botella in self.lista_botella:
            if botella.material == tipo_botella:
                self.lista_botella.remove(botella)
                print("Botella eliminada correctamente ")
                return
        print("No se encontró una botella con ese material ")
    
    def posicion_dato(self,capacidad):
        for i, botella in enumerate(self.lista_botella):
            if botella.capacidad == capacidad:
                return i
        return -1
        
    def contar_dato(self,tapa_contar):
        contador = 0
        for botella in self.lista_botella:
            if botella.tapa == tapa_contar:
                contador +=1 
        return contador
    
    def ordenar_lista(self):
        self.lista_botella.sort()
    
    def invertir_orden(self):
        self.lista_botella.reverse()
    
    def imprimir_datos(self):
        i = 1
        for botella in self.lista_botella:
            print("\n--- Botella "+ str(i) +" ---")
            print(f"{botella.imprimir_info()}")
            i += 1