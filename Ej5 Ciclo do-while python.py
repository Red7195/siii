#Ejercicio 5: Ciclo do-while simulado con while True

while True: #Bucle Infinito.
    contraseña = input("Ingrese Contraseña: ") #Se pide la contraseña.
    if contraseña == "1234": #Se compara con la contraseña correcta.
        break #Si Coincide, se rompe el bucle. 
    print("¡Acceso concedido!") #Mensaje final cuando la contraseña es correcta