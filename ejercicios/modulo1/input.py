# manejar inputs
#1 saludo personalizado
#name=input("Ingrese su nombre: ")
#print("Hola mundo",name)

#2. control de decision en base a datos del usuario

name=input("ingrese su nombre: ")

entrada= input("tiene entrada(s/n):")

tieneEntrada = entrada.upper()=="s".upper()

edad = input("dime tu edad: ")
edad= int(edad)
acceso= tieneEntrada and (edad>=18)

print(acceso)