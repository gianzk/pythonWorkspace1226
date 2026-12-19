from modelo.bd import db
from sqlite3 import Connection
class User:
    def __init__(self,name,correo,edad):
        self.name= name
        self.correo =correo
        self.edad = edad

    def usuarioCall(self):
        print("llamando usuario ...")

    def __str__(self):
        return f"el usuario fue creado con nombre {self.name} y correo {self.correo}"


class Userdb:

    def __init__(self):
        self.database = db("sistemav0.db")
        self.conexion:Connection = self.database.conexion
    def registreUsuarios(self,tuplaUsuarios):
        sentencia = f"""
                INSERT INTO usuarios VALUES
                {tuplaUsuarios}
        """
        print(sentencia,"sentenciaaaa")
        cursor = self.conexion.cursor()
        cursor.execute(sentencia)
        self.conexion.commit()
