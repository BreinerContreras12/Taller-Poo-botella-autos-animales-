from Mamifero import Mamifero
from Reptil import Reptil
from Pez import Pez
from Ave import Ave
from Insecto import Insecto
from Base_datos import Base_datos
BD = Base_datos()

while True:

    print("\n--- Bienvenido al menu usuario ---")
    print("1. Agregar animal")
    print("2. Agregar elementos de otra lista al final de la lista")
    print("3. Mostrar lista de animales")
    print("4. Insertar animal en una posicion especifica")
    print("5. Eliminar primer elemento animal que coincide con valor especificado")
    print("6. Eliminar animal en la posicion especificada")
    print("7. Devolver la posicion del primer elemento de la lista que coincide con el valor especificado")
    print("8. Contar el numero de veces que un animal aparece en la lista")
    print("9. Ordenar los elementos de la lista")
    print("10. Invertir el orden de los elementos")
    print("11. Salir")
    op = int(input("Ingrese una opcion: "))

    match op:

        case 1:
            print("¿A que tipo pertenece el animal?")
            tipo = (input(" Ave | Insecto | Mamifero | Pez | Reptil: "))
            nombre = input("Nombre: ")
            edad = input("Edad: ")
            habitat = input("Habitat: ")
            dieta = input("Dieta: ")
            tamaño = input("Tamaño: ")
            color = input("Color: ")
            
            if tipo == "ave":
                ave_animal = Ave(tipo,nombre,edad,habitat,dieta,tamaño,color)
                BD.agregar_animal(ave_animal)

            if tipo == "insecto":
                insecto_animal = Insecto(tipo,nombre,edad,habitat,dieta,tamaño,color)
                BD.agregar_animal(insecto_animal)

            if tipo == "mamifero":
                mamifero_animal = Mamifero(tipo,nombre,edad,habitat,dieta,tamaño,color)
                BD.agregar_animal(mamifero_animal)

            if tipo == "pez":
                pez_animal = Pez(tipo,nombre,edad,habitat,dieta,tamaño,color)
                BD.agregar_animal(pez_animal)

            if tipo == "reptil":
                reptil_animal = Reptil(tipo,nombre,edad,habitat,dieta,tamaño,color)
                BD.agregar_animal(reptil_animal)

            else:
                print("Opcion no disponible")

            print("animal agregado.")
            
        case 2:
            otra_lista = [Ave("ave", "paloma","1 mes","ciudad","maiz","pequeño","marron")]
            BD.extender_lista(otra_lista)
            print("Elementos agregados.")

        case 3:
            print("\n--- Lista actual ---")
            BD.imprimir_datos()

        case 4: 
            pos = int(input("Posición: ")) -1
            tipo = (input(" Ave | Insecto | Mamifero | Pez | Reptil: "))
            nombre = input("Nombre: ")
            edad = input("Edad: ")
            habitat = input("Habitat: ")
            dieta = input("Dieta: ")
            tamaño = input("Tamaño: ")
            color = input("Color: ")
            
            if tipo == "ave":
                ave_animal = Ave(tipo,nombre,edad,habitat,dieta,tamaño,color)
                BD.agregar_animal_por_pos(pos,ave_animal)

            if tipo == "insecto":
                insecto_animal = Insecto(tipo,nombre,edad,habitat,dieta,tamaño,color)
                BD.agregar_animal_por_pos(pos,insecto_animal)

            if tipo == "mamifero":
                mamifero_animal = Mamifero(tipo,nombre,edad,habitat,dieta,tamaño,color)
                BD.agregar_animal_por_pos(pos,mamifero_animal)

            if tipo == "pez":
                pez_animal = Pez(tipo,nombre,edad,habitat,dieta,tamaño,color)
                BD.agregar_animal_por_pos(pos,pez_animal)

            if tipo == "reptil":
                reptil_animal = Reptil(tipo,nombre,edad,habitat,dieta,tamaño,color)
                BD.agregar_animal_por_pos(pos,reptil_animal)

            print("Insertado correctamente.")
            
        case 5:
            tipo_animal = input("Tipo de animal a eliminar: ")
            BD.eliminar_dato(tipo_animal)
            
        case 6:
            pos = int(input("Posición a eliminar: "))-1
            BD.eliminar_dato_lista(pos)
            
        case 7:
            color_animal = input("Color a buscar: ")
            pos = BD.posicion_dato(color_animal)

            if pos != -1:
                print("La posición es:", pos+1)
            else:
                print("No se encontró un animal con ese color")
            
        case 8:
            tamaño_contar = input("Tamaño de animal a contar: ")
            contador = BD.contar_dato(tamaño_contar)
            if contador == 1:
                print (f"Hay {contador} animal con esa tamaño")
            else:
                print(f"Hay {contador} animales con ese tamaño")
            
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
