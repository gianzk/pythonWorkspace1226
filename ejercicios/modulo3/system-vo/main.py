from vista.menu import callMenu
from controlador.servicios import servicesMenu

if __name__ == "__main__":
    while True:
        opcion = callMenu()
        print("esta es la opcion", opcion)
        servicesMenu(opcion)
        break