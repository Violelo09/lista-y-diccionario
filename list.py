nombres = ["Ana", "Luis", "Carlos", "Marta"]

while True:
    print("\n--- MENÚ ---")
    print("1. Agregar un nombre nuevo")
    print("2. Mostrar la lista de nombres")
    print("3. Cambiar un nombre existente")
    print("4. Eliminar un nombre de la lista")
    print("5. Salir")
    
    opcion = input("Elija una opción: ")
    
    if opcion == "1":
        nuevo = input("Ingrese el nombre que desea agregar: ")
        if nuevo in nombres:
            print("El nombre ya existe en la lista.")
        else:
            nombres.append(nuevo)
            print("Nombre agregado exitosamente.")
    
    elif opcion == "2":
        print("\nLista de nombres:")
        for n in nombres:
            print(f"- {n}")
    
    elif opcion == "3":
        viejo = input("Ingrese el nombre que desea cambiar: ")
        if viejo in nombres:
            nuevo = input("Ingrese el nuevo nombre: ")
            indice = nombres.index(viejo)
            nombres[indice] = nuevo
            print("Nombre cambiado exitosamente.")
        else:
            print("El nombre no existe en la lista.")
    
    elif opcion == "4":
        eliminar = input("Ingrese el nombre que desea eliminar: ")
        if eliminar in nombres:
            nombres.remove(eliminar)
            print("Nombre eliminado exitosamente.")
        else:
            print("El nombre no existe en la lista.")
    
    elif opcion == "5":
        print("¡Hasta luego!")
        break
    
    else:
        print("Opción inválida. Por favor, elija un número del 1 al 5.")