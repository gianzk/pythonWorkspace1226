"""
Sistema inmobiliario - esqueleto base.

Menu interactivo con rich + pyfiglet. Cada alumno agrega las funcionalidades.

Funcionalidades a implementar (TODO):
  - Usuarios: agregar, login, cerrar sesion
  - Productos: crear, listar, detalle, editar, cambiar estado,
    buscador, filtro
  - Clientes: registrar, listar, estados, evaluacion
  - Transacciones: crear venta, asociar cliente a producto,
    marcar producto como reservado o vendido
  - Simulacion de credito: Monto, TEA, Plazo -> cuota = M*i / (1-(1+i)^-n)
  - Pagos de cliente y documentos asociados a la propiedad
  - Reportes: ventas e ingresos

Analisis previo:
  - Clases: Usuarios, Clientes, Productos ...
  - Funciones: metodos de cada clase
  - Atributos: caracteristicas de cada clase
"""
from rich.console import Console
from rich.prompt import Prompt
import pyfiglet

from config.config import ConfigBd
from config.email import EmailService
from usuarios.userservices import Login

console = Console()


def getMenu(conn):
    """Menu principal."""
    titulo = pyfiglet.figlet_format("SISTEMA INMOBILIARIO", font="slant")
    console.print(titulo, style="bold cyan")

    while True:
        console.print("[bold white]1.[/bold white] Login")
        console.print("[bold white]2.[/bold white] Salir")
        opcion = Prompt.ask("Elige una opcion")

        if opcion == "1":
            # TODO: pedir email y password, llamar a Login(...) y mostrar el menu del usuario
            pass
        elif opcion == "2":
            break
        else:
            console.print("[red]Opcion invalida[/red]")


if __name__ == "__main__":
    config = ConfigBd()
    emailService = EmailService()
    getMenu(config.bd)