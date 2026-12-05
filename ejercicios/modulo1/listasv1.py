# hacer el mercado

producto = input("ingrese su producto:")

lista_mercado=[]

if producto in lista_mercado:
    print("producto ya existe")
    producto = input("ingresa otro producto:")
    lista_mercado.append(producto)
else:
    lista_mercado.append(producto)

producto = input("ingrese su producto:")
if producto in lista_mercado:
    print("producto ya existe")
    producto = input("ingresa otro producto:")
    lista_mercado.append(producto)
else:
    lista_mercado.append(producto)


producto = input("ingrese su producto:")
if producto in lista_mercado:
    print("producto ya existe")
    producto = input("ingresa otro producto:")
    lista_mercado.append(producto)
else:
    lista_mercado.append(producto)


print("la lista del mercado es: ", lista_mercado)
    