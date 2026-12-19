import os
from modelo.data import *
from modelo.user import * 
import re

def servicesMenu(opcion):
    print('ruta3', os.getcwd())
    if opcion =='1':
        user = crearUsuario()
        print(type(user))
        print(user)
    if opcion =='2':
        crearArchivo()

    if opcion == '3':
        registrarUsuario()
        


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

def registrarUsuario():
    tupla_registro=validaciones()
    try:
        user_modelo=Userdb()
        user_modelo.registreUsuarios(tupla_registro)
    except Exception as e :
        print(e,"error RegistraUsuario")


def validaciones():
    name = input("ingrese su nombre")
    while True:
        isValidCorreo= False
        isValidEdad =False
        while True:
            correo = input("ingrese su correo")
            PATRON_CORREO = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")
            if bool(PATRON_CORREO.match(correo.strip())):
               isValidCorreo=True
               break
        while True:
            edad = int(input("ingrese su edad"))
            if edad >18 and edad<90:
                isValidEdad = True
                break
        if isValidCorreo and isValidEdad:
            break

    return (name,correo,edad)