ingresos = float(input("Ingresa tus ingresos anuales:")) # "10000" # casteo de datos
tasa= 0

if ingresos<=10000:
    tasa = 5
elif ingresos>10000 and ingresos<=20000:
    tasa = 8
elif ingresos>20000 and ingresos<=30000:
    tasa = 12
elif ingresos>30000 and ingresos<=40000:
    tasa = 15
else:
    tasa= 20


if tasa > 0:
    renta =(ingresos*tasa)/100   
    valorneto=None
    print(f"su impuesto a la renta {tasa} es : {renta}")
else:
    print("Valores incorrectos",type(ingresos))