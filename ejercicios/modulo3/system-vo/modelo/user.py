class User:
    def __init__(self,name,correo):
        self.name= name
        self.correo =correo

    def usuarioCall(self):
        print("llamando usuario ...")

    def __str__(self):
        return f"el usuario fue creado con nombre {self.name} y correo {self.correo}"