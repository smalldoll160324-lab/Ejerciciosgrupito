# Crear tupla Python
tuplaPares = (2, 4, 6, 8, 10, 12, 14, 16, 18)
print(tuplaPares)

# También pueden declararse sin (), separando por , todos los elementos.
tupla = 1, 2, 3
print(type(tupla))
print(tupla)

""" Las tuplas son tipos inmutables, lo que significa que una vez asignado
su valor, no puede ser modificado. Si se intenta, se tiene un TypeError."""
tuplaPares[6] = 5

# Al igual que las listas, las tuplas también pueden ser anidadas.
tuplaAnidada = 1, 2, ('a', 'b'), 3
print(tuplaAnidada[2][0])

# Es posible convertir una lista en tupla usando la función tuple().
impares = [1, 3, 5, 7, 9, 11]
tupla = tuple(impares)
print(type(tupla))
print(tupla)
# Se puede iterar una tupla de la misma forma que se hace con las listas.
tuplaPares = (2, 4, 6, 8, 10, 12, 14, 16, 18)
for num in tuplaPares:
    print(num)


# Y se puede también asignar el valor de una tupla con n elementos a n variables.
t = (1, 2, 3)
x, y, z = t
print(x, y, z) #1 2 3


# Es posible crear una tupla de un solo elemento. Para ello se usa , antes del
# paréntesis, porque de lo contrario (2) sería interpretado como int.
tupla = (2,)
print(type(tupla))


# Métodos tuplas
# El método count() cuenta el número de veces que el objeto
# pasado como parámetro se ha encontrado en la lista.
num = [1, 1, 1, 3, 5]
print(num.count(1))


# El método index() busca el objeto que se le pasa como parámetro
# y devuelve el índice en el que se ha encontrado.
l = [7, 7, 7, 3, 5]
print(l.index(5))

# En el caso de no encontrarse, se devuelve un ValueError.
print(l.index(35))


# El método index() también acepta un segundo parámetro opcional,
# que indica a partir de qué índice empezar a buscar el objeto.
l = [7, 7, 7, 3, 5]
print(l.index(value=7, start=2))