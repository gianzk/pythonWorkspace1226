import sqlite3


conexion = sqlite3.connect('miprimer.db')
cursor = conexion.cursor()
sentencia = """
CREATE TABLE IF NOT EXISTS usuarios(
    nombre VARCHAR(100),
    edad INTEGER,
    email VARCHAR(100),
    cargo VARCHAR(100)
)
"""


cursor.execute(sentencia)
conexion.commit() # verificar , dar check a mi ejecucion
conexion.close()