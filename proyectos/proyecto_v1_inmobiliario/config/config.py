import sqlite3


class ConfigBd:
    """Conexion y estructura de la base de datos SQLite."""

    def __init__(self):
        self.bd = self.createBd()
        self.createDatabase()  # migracion
        self.populate()        # semilla

    def createBd(self):
        # TODO: conectar a 'bd-si.db' y retornar la conexion
        return sqlite3.connect("bd-si.db")

    def discontecBd(self):
        # TODO: cerrar la conexion si existe
        pass

    def createDatabase(self):
        """TODO: crear las tablas con CREATE TABLE IF NOT EXISTS.

        Tablas sugeridas:
          - usuarios_sistema (id_usuario, email, password, nombre, apellido, tipo_usuario, estado)
          - clientes
          - productos (propiedades)
          - documentos
          - pagos
          - transacciones
          - reportes
        Las columnas de ejemplo estan en datos.txt
        """
        pass

    def populate(self):
        """TODO: insertar datos semilla (ver datos.txt)."""
        pass