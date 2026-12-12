# captura y te describe cualquier eror
try:
    #print(0/0)
    lista=[1,2,3,4]
    tupla = (10,10,10)
    #print(lista[10])
    tupla[1]=10
    pass
except Exception as e:
    print("Ocurrio un error: ",e)
