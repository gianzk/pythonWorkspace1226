# programa que evalue a una persona si califica a un prestamo

risk=0.5
montoMaximo=200000

# pedir al usuario datos
name = input("ingrese su nombre:")
salario = float(input("ingrese su salario:"))
isDepend = input("es dependiente(S/N)")

factorPrestamo = 2.5
if isDepend.upper() == "S".upper() :
    factorPrestamo=factorPrestamo+1 # factor+=1


montoPresta = salario*factorPrestamo

if risk*montoMaximo>=montoPresta:
    print(f"Felicidades {name}, tu prestamo fue pre aprobado")
else:
    print(f"Lo lamento {name}, tu prestamo no fue pre aprobado")



print("Termino programa")