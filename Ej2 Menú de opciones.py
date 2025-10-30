#ejercicio 2: Menú con if/elif

print("1. Ver mensaje A") #se muestran las opciones del menú.
print("2. Ver mensaje B")
print("3. Salir")
opcion = int(input("Selecciona una opción: ")) #Se pide al usuario elegir una opción.
if opcion == 1: #Si el usuario elige 1. . . . .
    print("Elegiste la opcion A.") #Se muestra el mensaje A.
elif opcion == 2: #Si elige 2....
    print("Elegiste la opción B.") #Se muestra el mensaje B.
elif opcion == 3: #Si elige 3.....
    print("Saliendo....") #Se sale del menú.
else:
    print("Opción Inválida.") #Si no coincide con ninguna opción , Se muestra error.