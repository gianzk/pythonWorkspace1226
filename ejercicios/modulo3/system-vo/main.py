from vista.menu import callMenu
from controlador.servicios import servicesMenu
from modelo.bd import db


if __name__ == "__main__":
    database = db("sistemav0.db")
    while True:
        opcion = callMenu()
        print("esta es la opcion", opcion)
        servicesMenu(opcion)
        break
