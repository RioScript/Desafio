import requests

#Url de la cual se extraen los datos
response = requests.get('https://jsonplaceholder.typicode.com/posts/')

#Lista completa de datos
data = response.json()

#Ultimos 10 datos
last_ten = data[-10:]

#Bucle para imprimir cada objeto en una linea diferente
for item in last_ten:
    print(item)