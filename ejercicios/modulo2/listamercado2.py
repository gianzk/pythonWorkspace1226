productos = int(input("ingrese cantidad de productos:"))
lista_mercado=[]

while productos>0:
    producto=input("ingresa un producto:")
    if producto in lista_mercado:
        print("error producto ya esta ingresado")
    else:
        lista_mercado.append(producto)
        productos-=1

    print(producto,lista_mercado,productos)

print("lista de mercado compelta",lista_mercado)
