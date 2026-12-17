import os
from modelo.data import *
from modelo.user import * 
def servicesMenu(opcion):
    print('ruta3', os.getcwd())
    if opcion =='1':
        user = crearUsuario()
        print(type(user))
        print(user)
    if opcion =='2':
        crearArchivo()

    if opcion == '3':
        print(infoSystem)
        


def crearUsuario():
    name = input("ingrese su nombre")
    correo = input("ingrese su correo")
    edad = int(input("ingrese su edad"))
    if edad >=18 and edad <=65:
        return User(name,correo)
    else:
        print("ingrese otra edad")


def crearArchivo():
    usuarioTmp= crearUsuario()
    ruta = os.getcwd()
    file_path = os.path.join(ruta,'ejercicios/modulo3/system-vo','file2.txt')
    with open(file_path,mode='+a') as file:
        file.write(str(usuarioTmp))