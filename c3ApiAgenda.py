#Funciones para modificar listas

"""
Cambiar un valor: lista[indice] = nuevo_valor
Añadir elementos:

● .append(item): Añade al final.
● .insert(indice, item): Añade en una posición específica.
Eliminar elementos:

● .remove(valor): Elimina la primera aparición de un valor.
● .pop(indice): Elimina y devuelve el elemento de un índice (el último por defecto).
"""

colores = ["rojo", "verde", "azul"]
print(f"Lista original: {colores}")

colores[1] = "amarillo" # Cambiamos 'verde'
print(f"Después de cambiar: {colores}")

colores.append("violeta") # Añadimos al final
print(f"Después de append: {colores}")

color_eliminado = colores.pop(0) # Eliminamos 'rojo'
print(f"Eliminamos {color_eliminado}, la lista queda: {colores}")

"""
Asignar una lista no la copia, ¡crea una referencia!
Modificar la "copia" afectará a la original.
Para copiar de verdad:
● Usar el método .copy()
● Usar slicing [:]
"""

lista_a = [1, 2, 3]
lista_b = lista_a # ¡Esto NO es una copia!
lista_c = lista_a.copy() # ¡Esto SÍ es una copia!

lista_b.append(4)

print(f"Lista A: {lista_a}") # Se modificó también
print(f"Lista B: {lista_b}")
print(f"Lista C: {lista_c}") # Se mantuvo intacta


"""Listas - Recorrido y Operaciones
Útiles

Recorrer con un bucle for:

Funciones y métodos comunes:

● len(lista): Número de elementos.
● in: Operador para verificar pertenencia.
● .sort(): Ordena la lista original.
● sorted(lista): Devuelve una copia ordenada.
"""

numeros = [4, 1, 8, 1, 5]

for num in numeros:
    print(f"Procesando el número: {num}")

print(f"La lista tiene {len(numeros)} elementos.")
print(f"¿Está el 8 en la lista? {8 in numeros}")

numeros.sort() # Modifica la lista original
print(f"Lista ordenada con .sort(): {numeros}")

#Desempaquetado de tuplas 

coordenadas = (1920, 1080)

# Desempaquetado
ancho, alto = coordenadas

print(f"Ancho de la pantalla: {ancho}px")
print(f"Alto de la pantalla: {alto}px")

# También funciona en bucles for con listas de tuplas
usuarios = [("juanperez", "juan@email.com"), ("ana_g", "ana@email.com")]
for usuario, email in usuarios:
    print(f"Procesando a {usuario} con email {email}")

#Slicing es un rebanado de string

    lenguaje = "Python"

# Acceso y slicing
print(lenguaje[0]) # P
print(lenguaje[-1]) # n
print(lenguaje[1:4]) # yth

# ¡Esto daría un error! Las cadenas son inmutables.
#lenguaje[0] = "J"