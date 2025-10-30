#Ejercicio 7: Acumulador y contador

suma = 0 #Variable para acumular la suma de los números.
for i in range(1,6): #Se repite 5 veces.
    numero = int(input(f"Ingresa el número {i}: ")) #Se pide cada número.
    suma += numero #Se acumula la suma.
    print("La suma total es: ", suma) # Se muestra el total.