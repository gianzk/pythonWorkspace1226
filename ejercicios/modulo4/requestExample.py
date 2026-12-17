import requests

response = requests.get(url="https://pokeapi.co/api/v2/pokemon?limit=100&offset=0")
responseFormat = response.json()

#print(responseFormat)


pokemones = responseFormat["results"]
next = responseFormat['next']
for i,j in enumerate(pokemones):
    print(i+1, j['name'])

flag = input("quieres ver mas pokemones(S/N)")

if flag.upper() =="S":
    response = requests.get(url=next)
    responseFormat = response.json()
    pokemones2= responseFormat['results']
    for i,j in enumerate(pokemones2):
        print(i+1, j['name'])