def calculoImpuestoRenta(montoAnual,tasa=10):
    namev2="gian"
    print(namev2)
    return montoAnual*tasa/100

name= input("ingrese su nombre: ")
monto = float(input("ingrese su renta anual: "))
renta = calculoImpuestoRenta(monto)
renta2= calculoImpuestoRenta(monto,25)

print(renta,renta2)
