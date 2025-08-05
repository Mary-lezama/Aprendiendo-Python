nombre = "mary"
apellido = "lezama"

#concatenacion usa el operador +
nombre_completo = nombre + " " + apellido
print(nombre_completo)


# Format string, son f-string
nombre_completo = f"{nombre} {apellido}"
print(nombre_completo)

#pedir datos
nombre = input("Por favor, ingrese su nombre:")
edad = int(input("Ahora, ingrese su edad:"))
print(f"Hola {nombre}, veo que tienes {edad} años. Bienvenido al curso python!")