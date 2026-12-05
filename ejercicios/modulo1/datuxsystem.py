# estructurar mejor la informacion

alumnos=[]
alumnos_desaprobados=[]
print("System Datux")
nombre=input("nombre de alumno: ")
curso = input("ingrese el curso: ")
nota1 = int(input("ingrese nota1: "))
nota2 = int(input("ingrese nota2: "))
nota3 = int(input("ingrese nota3: "))
nota4 = int(input("ingrese nota3: "))
dict_alumn = {
    nombre:{
        'curso':curso,
        'notas': [nota1,nota2,nota3,nota4]
    }
}

notas=dict_alumn[nombre]['notas']
promedio = (notas[0]+notas[1]+notas[2]+notas[3])/4
dict_alumn[nombre]['promedio']=promedio

if promedio>10:
    dict_alumn[nombre]['aprobado']=True
else:
    alumnos_desaprobados.append(dict_alumn[nombre])

print(dict_alumn)