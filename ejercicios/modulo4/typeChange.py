import requests

url = "https://api.apis.net.pe/v1/tipo-cambio-sunat"
result = requests.get(url)
# codigo http 
print(result)

data = result.json()

print(data)

print("Cambia dolares")
dolares =float(input("ingrese dolares a cambiar"))
soles = dolares*data["venta"]

print(f"por esa cantidad de dolares te doy {soles} soles")