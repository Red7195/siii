#Ejercicio 4: Ciclo While con validación

numero = int(input("Ingresa un número positivo: ")) #Se pide un número al usuario.
while numero < 0: #Mientras el número sea negativo....
    numero = int(input("Número inválido. intentalo de nuevo: ")) #Se solicita nuevamente.
    print(f"¡Correcto! Ingresaste: {numero}") # Cuando sea positivo, se confirma.