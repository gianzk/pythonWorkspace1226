#Reporte de notas
# pedir una cantidad de alumnos , y sus notas de cada uno , ordenar de mayor a menor nota

alumnos={}
n = int(input("Cuantos alumnos ? "))

for i in range(n):
    nombre = input(f"Nombre del alumno {i+1}: ")
    notas =[]
    for j in range(4): # 0,1,2,3
        while True:
            nota = float(input(f"ingrese la nota {j+1}: "))
            if nota >0 and nota <=20:
                notas.append(nota)
                break
            else:
                print("Ingresa un numero entre 0 y 20")
    alumnos[i]={'name':nombre,'notas':notas}
ranking=[]
for j in alumnos.items():
    key,value = j
    promedio=sum(value['notas'])/len(value['notas'])
    ranking.append([promedio,value['name']])

ranking.sort(reverse=True) # false de menor a mayor
print(len(ranking))
for k,j in enumerate(ranking):
    print(k,j)


l= [10,20,30,40]

# suma clasica
suma = 0 
for i in l:
    suma+=i

print(suma)
