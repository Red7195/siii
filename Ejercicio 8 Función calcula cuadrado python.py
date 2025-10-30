#Ejercicio 8: Función que calcula el cuadrado 

def elevar_al_cuadrado(n: int) -> int: #Se define la función con parámetro n.
    return n*n #Devuelve el cuadrado del número.
numero = int (input("Ingresa un número: ")) #Se pide un número al usuario.
resultado = elevar_al_cuadrado(numero) #Se llama a la función.
print(f"EL cuadrado de {numero} es {resultado}") #Se Muestra el Resultado.