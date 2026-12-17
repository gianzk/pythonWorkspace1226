from modelo.data import *
from modelo.user import * 
def servicesMenu(opcion):
    if opcion =='1':
        user = crearUsuario()
        print(type(user))
        print(user)

    if opcion == '3':
        print(infoSystem)
        


def crearUsuario():
    name = input("ingrese su nombre")
    correo = input("ingrese su correo")
    return User(name,correo)
    