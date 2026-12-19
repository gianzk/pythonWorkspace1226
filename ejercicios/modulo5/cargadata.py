import pandas as pd

#df = pd.read_csv('./src/input/primary_results.csv',sep=',')
# primera forma ruta absoluta
#df = pd.read_csv('C:\\Users\\User\\Desktop\\courseWorkspace\\workspacepy1226\\Modulo5\\src\\input\\primary_results.csv',sep=',')
# ruta relativa
df = pd.read_csv('./Modulo5/src/input/primary_results.csv',sep=',')

print(df.head())

# operadores de moverse en la termina
# avanzar \
# retroceder ..
# posicionarse .
