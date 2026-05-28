import gspread
from oauth2client.service_account import ServiceAccountCredentials
import requests

#Url de la cual se extraen los datos
baseUrl = requests.get('https://jsonplaceholder.typicode.com/posts/')

#Lista completa de datos
data = baseUrl.json()

#Ultimos 10 datos
last_ten = data[-10:]

#Objeto vacio para ir guardando los 10 objetos uno por uno
save_object = []

#Bucle para guardar las propiedades del objeto
for item in last_ten:
    user_id = item["userId"]
    post_id = item["id"]
    title = item["title"]
    body = item["body"]

    current_object = [user_id, post_id, title, body]

    #Guardar el objeto actual en el objeto general
    save_object.append(current_object)

#Bloque de codigo para introducir los datos en excel
scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]

creds = ServiceAccountCredentials.from_json_keyfile_name(
    "credentials.json",
    scope,
)

client = gspread.authorize(creds)

sheet = client.open("Posts Obtenidos").sheet1

sheet.append_rows(save_object)

print("Datos guardados")
