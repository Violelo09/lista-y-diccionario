nombres = ["Ana", "Luis", "Carlos", "Marta"]

print("1. Cambiar un nombre nuevo") # Mostrar el menu
print("2. Mostrar la lista de nombres")
print("3. Cambiar un nombre existente")
print("4. Eliminar un nombre de la lista")

opcion = input("Elija una opcion: ")

# Opcion 1
if opcion == "1":
    nuevo = input("Ingrese el nombre que desea agregar: ") # Agregar nombres
    if nuevo in nombres: # Validar que no esta repetido
        print("El nombre ya existe en la lista.")
    else:
        nombres.append(nuevo)
        print("Nombre agregado exitosamente.")

# Opcion 2
elif opcion == "2": 
    for n in nombres:
        print(n) # n: muestra toda la lista

# Opcion 3
elif opcion == "3": # Cambiar un nombre existente
    viejo = input("Ingrese el nombre que desea cambiar: ")
    if viejo in nombres: # Mira si este en la lista 
        nuevo = input("Ingrese el nuevo nombre: ") # Inglesa el nuevo nombre
        indice = nombres.index(viejo) # Busca que posicion tiene el nombre viejo
        nombres[indice] = nuevo # Agrega el nuevo nombre en la posicion del viejo
        print("Nombre cambiado exitosamente.")
    else:
        print("El nombre no existe en la lista.")


# Opcion 4
elif opcion == "4": # Eliminar un nombre de la lista
    eliminar = input("Ingrese el nombre que desea eliminar: ")
    if eliminar in nombres:
        nombres.remove(eliminar)
        print("Nombre eliminado exitosamente.")
    else:
        print("El nombre no existe en la lista.")

else:
    print("Opción inválida.")
