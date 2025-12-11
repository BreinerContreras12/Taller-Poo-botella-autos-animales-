from Botella_plastica import Botella_plastica
from Botella_Vidrio import Botella_vidrio
from Base_datos import Base_datos
BD = Base_datos()

while True:

    print("\n--- Bienvenido al menu usuario ---")
    print("1. Agregar botella")
    print("2. Agregar elementos de otra lista al final de la lista")
    print("3. Mostrar lista de botellas")
    print("4. Insertar botella en una posicion especifica")
    print("5. Eliminar primer elemento botella que coincide con valor especificado")
    print("6. Eliminar botella en la posicion especificada")
    print("7. Devolver la posicion del primer elemento de la lista que coincide con el valor especificado")
    print("8. Contar el numero de veces que una botella aparece en la lista")
    print("9. Ordenar los elementos de la lista")
    print("10. Invertir el orden de los elementos")
    print("11. Salir")
    op = int(input("Ingrese una opcion: "))

    match op:

        case 1:
            print("¿Que material es la botella?")
            material = (input("Plástico | Vidrio : "))
            capacidad = input("Capacidad: ")
            forma = input("Forma: ")
            diseño = input("Diseño: ")
            tapa = input("Tapa: ")
            grabados = input("Grabados: ")
            
            if material == "plastica":
                botella_plastica = Botella_plastica(material,capacidad,forma,diseño,tapa,grabados)
                BD.agregar_botella(botella_plastica)
            else:
                botella_de_vidrio = Botella_vidrio(material,capacidad,forma,diseño,tapa,grabados)
                BD.agregar_botella(botella_de_vidrio)

            print("Botella agregada.")
            
        case 2:
            otra_lista = [Botella_plastica("plastico", "1L","cilindrica","transparente","rosca","logo cristal")]
            BD.extender_lista(otra_lista)
            print("Elementos agregados.")

        case 3:
            print("\n--- Lista actual ---")
            BD.imprimir_datos()

        case 4: 
            pos = int(input("Posición: ")) -1
            material = (input("Plástica | Vidrio : "))
            capacidad = input("Capacidad: ")
            forma = input("Forma: ")
            diseño = input("Diseño: ")
            tapa = input("Tapa: ")
            grabados = input("Grabados: ")

            if material == "plastica":
                botella_plastica = Botella_plastica(material,capacidad,forma,diseño,tapa,grabados)
                BD.agregar_botella_por_pos(pos, botella_plastica)
            else:
                botella_de_vidrio = Botella_vidrio(material,capacidad,forma,diseño,tapa,grabados)
                BD.agregar_botella_por_pos(pos, botella_de_vidrio)

            print("Insertado correctamente.")
            
        case 5:
            tipo_botella = input("Tipo de botella a eliminar: ")
            BD.eliminar_dato(tipo_botella)
            
        case 6:
            pos = int(input("Posición a eliminar: "))-1
            BD.eliminar_dato_lista(pos)
            
        case 7:
            capacidad = input("Capacidad a buscar: ")
            pos = BD.posicion_dato(capacidad)

            if pos != -1:
                print("La posición es:", pos+1)
            else:
                print("No se encontró una botella con esa capacidad")
            
        case 8:
            tapa_contar = input("Tipo de tapa de botella a contar: ")
            contador = BD.contar_dato(tapa_contar)
            if contador == 1:
                print (f"Hay {contador} botella con esa tapa")
            else:
                print(f"Hay {contador} botellas con esa tapa")
            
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

