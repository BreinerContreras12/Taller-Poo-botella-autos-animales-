from Auto_de_carga import Auto_de_carga
from Auto_de_trabajo import Auto_de_trabajo
from Auto_deportivo import Auto_deportivo
from Base_datos import Base_datos

BD = Base_datos()

while True:

    print("\n--- Bienvenido al menu usuario ---")
    print("1. Agregar auto")
    print("2. Agregar elementos de otra lista al final de la lista")
    print("3. Mostrar lista de auto")
    print("4. Insertar auto en una posicion especifica")
    print("5. Eliminar primer elemento auto que coincide con valor especificado")
    print("6. Eliminar auto en la posicion especificada")
    print("7. Devolver la posicion del primer elemento de la lista que coincide con el valor especificado")
    print("8. Contar el numero de veces que un auto aparece en la lista")
    print("9. Ordenar los elementos de la lista")
    print("10. Invertir el orden de los elementos")
    print("11. Salir")
    op = int(input("Ingrese una opcion: "))

    match op:

        case 1:
            print("¿A que tipo pertenece el auto?")
            tipo = (input(" Carga | Trabajo | Deportivo : "))
            color = input("Color: ")
            num_puertas = input("Numero de puertas: ")
            capacidad_pasajeros = input("Capacidad de pasajeros: ")
            tipo_combustible = input("Tipo de combustible: ")
            
            if tipo == "carga":
                auto_de_carga = Auto_de_carga(tipo,color,num_puertas,capacidad_pasajeros,tipo_combustible)
                BD.agregar_auto(auto_de_carga)

            elif tipo == "trabajo":
                auto_de_trabajo = Auto_de_trabajo(tipo,color,num_puertas,capacidad_pasajeros,tipo_combustible)
                BD.agregar_auto(auto_de_trabajo)
            else:
                auto_deportivo = Auto_deportivo(tipo,color,num_puertas,capacidad_pasajeros,tipo_combustible)
                BD.agregar_auto(auto_deportivo)

            print("Auto agregado.")
            
        case 2:
            otra_lista = [Auto_deportivo("deportivo", "azul","2","4","gasolina")]
            BD.extender_lista(otra_lista)
            print("Elementos agregados.")

        case 3:
            print("\n--- Lista actual ---")
            BD.imprimir_datos()

        case 4: 
            pos = int(input("Posición: ")) -1
            tipo = (input(" Carga | Trabajo | Deportivo : "))
            color = input("Color: ")
            num_puertas = input("Numero de puertas: ")
            capacidad_pasajeros = input("Capacidad de pasajeros: ")
            tipo_combustible = input("Tipo de combustible: ")

            if tipo == "carga":
                auto_de_carga = Auto_de_carga(tipo,color,num_puertas,capacidad_pasajeros,tipo_combustible)
                BD.agregar_auto_por_pos(pos,auto_de_carga)

            elif tipo == "trabajo":
                auto_de_trabajo = Auto_de_trabajo(tipo,color,num_puertas,capacidad_pasajeros,tipo_combustible)
                BD.agregar_auto_por_pos(pos,auto_de_trabajo)
            else:
                auto_deportivo = Auto_deportivo(tipo,color,num_puertas,capacidad_pasajeros,tipo_combustible)
                BD.agregar_auto_por_pos(pos,auto_deportivo)

            print("Insertado correctamente.")
            
        case 5:
            tipo_auto = input("Tipo de auto a eliminar: ")
            BD.eliminar_dato(tipo_auto)
            
        case 6:
            pos = int(input("Posición a eliminar: "))-1
            BD.eliminar_dato_lista(pos)
            
        case 7:
            color_auto = input("Color a buscar: ")
            pos = BD.posicion_dato(color_auto)

            if pos != -1:
                print("La posición es:", pos+1)
            else:
                print("No se encontró un auto con ese color")
            
        case 8:
            combustible = input("Tipo de combustible a contar: ")
            contador = BD.contar_dato(combustible)
            if contador == 1:
                print (f"Hay {contador} auto con esa tipo de combustible")
            else:
                print(f"Hay {contador} autos con esa tipo de combustible")
            
        case 9:
            BD.ordenar_lista()
            print("Lista ordenada.")
            
        case 10:

            BD.invertir_orden()
            print("Lista invertida.")
            
        case 11:
            print("Saliendo...")
            break

        case _:
            print("Opción no válida")


