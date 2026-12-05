data= {'1111': {'name': 'gian', 'cursos': ['python']}, '2222': {'name': 'juan', 'cursos': ['python', 'sql']}, '3333': {'name': 'pedro', 'cursos': ['python']}}
print(data)

for k in data.items():
    key,value=k
    print(key,value)
    print(f"El alumno con dni:{key} con datos : {value['name']}")