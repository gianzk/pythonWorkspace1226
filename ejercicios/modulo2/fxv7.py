texto = "This string will be split"

lista_textos=texto.split(" ")
lista_textos[1]="int"
print(lista_textos)
texto_final = " ".join(lista_textos)
print(texto_final)