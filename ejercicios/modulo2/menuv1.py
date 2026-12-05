MSG_BIENVENIDA="""
    BIENVENIDO DATUX
    1) REGISTRAR ALUMNO
    2) MOSTRAR LISTADO DE ALUMNOS
    3) BUSCAR ALUMNO POR DNI
    4) SALIR
"""

print(MSG_BIENVENIDA)
alumnos = {}

while True:
    opcion = int(input("ingrese su opcion: "))
    match opcion:
        case 1:
            fullname=input("ingresa el nombre del alumno:")
            dni=input("ingresa el dni del alumno:")
            cantidad_cursos=int(input("ingresa la cantidad de cursos del alumno"))
            cursos=[]
            while cantidad_cursos>0:
                curso=input("ingresa tu curso:")
                cursos.append(curso)
                cantidad_cursos-=1
            alumnos[dni]= {
                'name':fullname,
                'cursos':cursos                
            }
        case 2:
            print("Listado de alumnos")
            for k in alumnos.items():
                key,value=k
                print(key,value)
                print(f"El alumno con dni:{key} con datos : {value['name']}")
        case 3:
            dni_buscar = input("dame el dni del alumno a buscar: ")
            if dni_buscar in alumnos:
                alumno = alumnos[dni_buscar]
                print(alumno) # como lo mejoramos ???
                print(f"El alumno se llama {alumno["name"]} y esta en {len(alumno["cursos"])} cursos matriculados")
            else:
                print("el dni no existe")
        case 4:
            print("Hasta luego !!!")
            break
        case _:
            print("ingrese opcion correcta")
        
