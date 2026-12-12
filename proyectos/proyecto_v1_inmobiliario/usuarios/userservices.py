from sqlite3 import Connection

from config.email import EmailService


def getUser(email: str, con: Connection):
    """TODO: retornar el usuario con ese email (consulta parametrizada)."""
    raise NotImplementedError


def Login(email: str, password: str, conn: Connection):
    """TODO: validar credenciales.

    Retorna {"user": email, "type_user": tipo, "login": True} o False.
    """
    raise NotImplementedError


def WelcomeUser(email: str, emailService: EmailService):
    """TODO: enviar correo de bienvenida usando emailService."""
    raise NotImplementedError