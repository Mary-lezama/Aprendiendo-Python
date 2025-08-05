#Paso 1 Importar la libreria para comunicarnos con internet
import requests

#inicio del script

#pedimos datos
print("Iniciando recoleccion de datos para el webhook")

#Paso 2 Recolectamos datos

nombre_completo = input("por favot ingrese su nombre y apellido (name):")
fecha_hora_str = input("Ingresa la fecha y hora (startDate): ")
email_usuario = input("Ingrese su correo (email):")

#Definimos la URL 

webhook_url = "https://hook.eu2.make.com/2twmaph73tqqfy3ub6hsrdnr2ulommfd"

#Paso 4 organizamos los datos en un diccionario

datos_a_enviar = {
    "name": nombre_completo,
    "startDate": fecha_hora_str,
    "email" : email_usuario
}

#Paso 5 enviamos los datos al webhook
print("\nEnviando informacion...")
respuesta = requests.post(url=webhook_url, json=datos_a_enviar)

#Paso 6 mostramos la respuesta del servidor para verificar que salio bien 

print(f"Codigo de estado: ${respuesta.status_code}")  #200  = OK
print(f"Respuesta del servidor: ${respuesta.text}")

print("\nScript Finalizado")