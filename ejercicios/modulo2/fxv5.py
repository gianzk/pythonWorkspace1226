# concepto : divide y venceras 
# Problema = Fx(Fx',Fx'',.....,Fxn)

# Calcular el riesgo finaciero
# factores : salario , dependencia familiares, tipo de trabajo ,deudas pasadas => score financiero

def getInputs():
    info_familia=False
    info_dependencia=False
    name = input("Ingrese su NOMBRE ")
    dni = input("Ingrese su DNI ")
    salario = float(input("Ingrese su SALARIO "))
    tiene_familia = input("Ingrese si tiene famila (S/N)")
    tipo_trabajo = input("Es dependiente (S/N)")
    if tiene_familia.upper() == "S":
        info_familia = True
    if tipo_trabajo.upper() == "S":
        info_dependencia = True
    #return (name,salario,info_familia,info_dependencia)
    # structura JSON
    return {
        "name":name,
        "dni": dni,
        "salario":salario,
        "info_familiar":info_familia,
        "info_dependencia":info_dependencia
    }


def calculateDeudas(dni:str):
    # suponer que esto es una bd 
    deudas = {
        "9797":{
            "deuda":10000,
            "plazo":20
        },
        "64697":{
            "deuda":20000,
            "plazo":15
        }
    }
    #deudas[dni]
    #dni in deudas
    if not dni in deudas:
        return False

    return (deudas[dni]["deuda"],deudas[dni]["plazo"])

def ProgramaScore():
    # input => salario , dependecia familiares , tipo de trabajo 
    # calculo deudas pasadas
    # fx-inputs
    # fx-calculo dedudas
    # fx-obtenerScore
    opciones=getInputs()
    print(opciones, type(opciones))
    dni = opciones["dni"]
    salario = opciones["salario"]
    print(dni)
    info_usuario=calculateDeudas(dni)
    if info_usuario:
        cuota = info_usuario[0]/info_usuario[1]
    if cuota<salario/10:
        print(f"{opciones['name']},tiene el credito aprobado")
    else:
        print(f"{opciones['name']},no tiene el credito aprobado")
    pass


ProgramaScore()
