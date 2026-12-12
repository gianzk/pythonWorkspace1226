# recursividad 

# 1 hasta N => n*n+1/2
def sumarN(n:int):
    if n == 1:
        return 1
    else:
        return n + sumarN(n-1)

# n+ n-1+n-2 ..... 1
suma=sumarN(100)
print(suma)


