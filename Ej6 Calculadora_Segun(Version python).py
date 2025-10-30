#Ejercicio 6: Calculadora básica con menú

a = float(input("Ingrese el primer número: ")) #Se leen los dos operandos.
b = float(input("Ingrese el segundo número: "))

print("1. Sumar") #Se muestran las operaciones disponibles.
print("2. Restar")
print("3. Multiplicar")
print("4. Dividir")
opcion = int(input("Elige una opción: ")) #Se pide al usuario una opción.

if opcion == 1:
    resultado = a + b #Suma
    print("Resultado: ", resultado)
elif opcion == 2:
    resultado = a - b #Resta
    print("Resultado: ", resultado)
elif opcion == 3:
    resultado = a * b #Multiplicación
    print("Resultado: ", resultado)
elif opcion == 4:
    if b != 0: # Se valida que no haya división por cero.
        resultado = a % b #División
        print("Resultado: ", resultado)
    else:
        print("Error: división por cero.") #Alerta por si dividiste por cero.
else:
    print("Opción inválida.") #si la opcion no existe.