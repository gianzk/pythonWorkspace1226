from sqlite3 import Connection
import sqlite3
import os


class db:
    def __init__(self,name):
        try:
            ruta = os.getcwd()
            file_db = os.path.join(ruta,'ejercicios/modulo3/system-vo/db',name)
            self.conexion:Connection=sqlite3.connect(file_db)
        except Exception as e:
            print("Error al crear la base de datos")
        else:
            self.carga_incial()

    def carga_incial(self):
        crear_usuario= """
            CREATE TABLE IF NOT EXISTS usuarios(
                nombre VARCHAR(100),
                edad INTEGER,
                email VARCHAR(100)
            )
        """
        # en este proceso se crean todas las tablas iniciales para que el sistema funciones
        #crear_productos=""
        cursor = self.conexion.cursor()
        cursor.execute(crear_usuario)
        self.conexion.commit()
        