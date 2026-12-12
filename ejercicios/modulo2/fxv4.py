def evaluar_par(num:int):
    is_par = True
    if not num%2==0:
        is_par = False
    return is_par

num_evaluado=int(input("ingresa un numero a evaluar"))
is_par = evaluar_par(num_evaluado)
print(is_par)
