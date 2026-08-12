# [1:04 p. m., 12/8/2026] ‘: l…
# [5:07 p. m., 12/8/2026] Zhari: #1
# numeros = [4, 2, 4, 7, 2, 9, 7, 1]

# unicos = []

# for n in numeros:
#     if n not in unicos:
#         unicos.append(n)

# print(unicos)

# 2
# lista = [10, 20, 30, 40, 50]
# k = 2

# k = k % len(lista)

# rotada = lista[-k:] + lista[:-k]

# print(rotada)

# 3
# numeros = [15, 8, 22, 22, 4, 17, 15]

# mayor = max(numeros)
# sin_mayor = []

# for n in numeros:
#     if n != mayor:
#         sin_mayor.append(n)
# if len(sin_mayor) == 0:
#     print("No existen al menos dos valores diferentes")
# else:
#     segundo = max(sin_mayor)
#     print(segundo)
    
# 4
#     numeros = [4, 7, 1, 9, 3, 6]
# objetivo = 10

# pares = []

# for i in range(len(numeros)):
#     for j in range(i + 1, len(numeros)):
#         if numeros[i] + numeros[j] == objetivo:
#             pares.append((numeros[i], numeros[j]))

# print(pares)

# 5
# ventas = [120, 450, 320, 180, 450, 700, 230, 120, 900]

# total = sum(ventas)
# promedio = total / len(ventas)

# mayor_venta = max(ventas)
# dia_mayor = ventas.index(mayor_venta) + 1

# menor_venta = min(ventas)
# dia_menor = ventas.index(menor_venta) + 1

# superiores = []
# for v in ventas:
#     if v > promedio:
#         superiores.append(v)

# dias_encima = len(superiores)

# print("Venta total:", total)
# print("Promedio:", promedio)
# print("Día con mayor venta:", dia_mayor)
# print("Día con menor venta:", dia_menor)
# print("Días por encima del promedio:", dias_encima)
# print("Ventas superiores al promedio:", superiores)

# 6
# futbol = {"Ana", "Luis", "Carlos", "Marta", "Pedro"}
# baloncesto = {"Luis", "Marta", "Sofia", "Pedro"}
# natacion = {"Ana", "Carlos", "Sofia", "Juan"}

# tres_actividades = futbol & baloncesto & natacion

# dos_actividades = set()
# for estudiante in (futbol | baloncesto | natacion):
#     conteo = 0
#     if estudiante in futbol:
#         conteo += 1
#     if estudiante in baloncesto:
#         conteo += 1
#     if estudiante in natacion:
#         conteo += 1
#     if conteo == 2:
#         dos_actividades.add(estudiante)

# solo_futbol = futbol - baloncesto - natacion

# todos = futbol | baloncesto | natacion

# futbol_no_baloncesto = futbol - baloncesto

# print("Practican las tres:", tres_actividades)
# print("Practican exactamente dos:", dos_actividades)
# print("Solamente fútbol:", solo_futbol)
# print("Todos los estudiantes:", todos)
# print("Fútbol pero no baloncesto:", futbol_no_baloncesto) 

# Ejercicio 7

# inventario_lunes = {"A01", "A02", "A03", "A05", "A07", "A10"}
# inventario_viernes = {"A01", "A03", "A04", "A05", "A08", "A10"}

# print("Permanecieron:", inventario_lunes & inventario_viernes)
# print("Nuevos del viernes:", inventario_viernes - inventario_lunes)
# print("Desaparecieron:", inventario_lunes - inventario_viernes)
# print("Todos:", inventario_lunes | inventario_viernes)
# print("Cambiaron:", inventario_lunes ^ inventario_viernes)

# # Ejercicio 8
# texto = """
# Python permite trabajar con listas, conjuntos, tuplas y diccionarios.
# Los conjuntos eliminan elementos repetidos y las listas mantienen el orden.
# """

# texto = texto.lower()
# texto = texto.replace(",", "").replace(".", "")

# palabras = set(texto.split())

# print("Palabras diferentes:", palabras)
# print("Cantidad:", len(palabras))

# largas = set()

# for palabra in palabras:
#     if len(palabra) > 6:
#         largas.add(palabra)

# print("Palabras con más de 6 caracteres:", largas)

# # Ejercicio 9
# ana = {"python", "fotografia", "viajes", "musica", "lectura"}
# carlos = {"python", "futbol", "viajes", "cine", "musica"}
# sofia = {"python", "fotografia", "cine", "musica", "arte"}

# print("Los tres:", ana & carlos & sofia)
# print("Solo Ana:", ana - carlos - sofia)
# print("Ana y Carlos:", (ana & carlos) - sofia)
# print("Todos:", ana | carlos | sofia)

# dos = (ana & carlos) | (ana & sofia) | (carlos & sofia)
# print("En dos personas:", dos)

# # Ejercicio 10
# usuarios_activos = {"ana", "carlos", "sofia", "pedro", "maria"}
# usuarios_admin = {"ana", "sofia"}
# usuarios_bloqueados = {"pedro", "maria"}

# pueden_ingresar = usuarios_activos - usuarios_bloqueados
# admins_habilitados = usuarios_admin & pueden_ingresar
# admins_bloqueados = usuarios_admin & usuarios_bloqueados

# print("Pueden ingresar:", pueden_ingresar)
# print("Admins habilitados:", admins_habilitados)
# print("Admins bloqueados:", admins_bloqueados)

# usuario = input("Ingrese usuario: ")

# if usuario in pueden_ingresar:
#     print("Puede ingresar")
# else:
#     print("No puede ingresar")

# # Ejercicio 11
# import math

# puntos = [
#     (2, 3),
#     (-1, 5),
#     (4, -2),
#     (0, 0),
#     (-3, -4)
# ]

# c1 = 0
# c2 = 0
# c3 = 0
# c4 = 0

# for x, y in puntos:

#     if x > 0 and y > 0:
#         c1 += 1
#     elif x < 0 and y > 0:
#         c2 += 1
#     elif x < 0 and y < 0:
#         c3 += 1
#     elif x > 0 and y < 0:
#         c4 += 1

# print("Cuadrante 1:", c1)
# print("Cuadrante 2:", c2)
# print("Cuadrante 3:", c3)
# print("Cuadrante 4:", c4)

# for x, y in puntos:
#     if x == 0 or y == 0:
#         print("Está sobre un eje:", (x, y))

# for x, y in puntos:
#     distancia = math.sqrt(x**2 + y**2)
#     print((x, y), "distancia:", distancia)

# # Ejercicio 12
# productos = [
#     ("P001", "Teclado", 85000, 12),
#     ("P002", "Mouse", 45000, 20),
#     ("P003", "Monitor", 750000, 5),
#     ("P004", "Audifonos", 120000, 8)
# ]

# total = 0

# for codigo, nombre, precio, cantidad in productos:
#     total += precio * cantidad

# print("Valor total:", total)

# mayor_precio = max(productos, key=lambda x: x[2])
# print("Mayor precio:", mayor_precio)

# mayor_cantidad = max(productos, key=lambda x: x[3])
# print("Mayor cantidad:", mayor_cantidad)

# for codigo, nombre, precio, cantidad in productos:
#     if precio * cantidad > 500000:
#         print("Supera $500.000:", nombre)

# mayor_valor = max(productos, key=lambda x: x[2] * x[3])
# print("Mayor valor de inventario:", mayor_valor[0], mayor_valor[1])

# # ejercicios13

#  import math
# import unicodedata
# ciudades = [
#     ("Bogotá", 4.7110, -74.0721),#
#     ("Medellín", 6.2442, -75.5812),
#     ("Cali", 3.4516, -76.5320),
#     ("Cartagena", 10.3910, -75.4794)
# ]


# def quitar_tildes(texto):
#     texto = unicodedata.normalize("NFD", texto)

#     return "".join(
#         caracter
#         for caracter in texto
#         if unicodedata.category(caracter) != "Mn"
#     )


# def buscar_ciudad(nombre):
#     nombre = quitar_tildes(nombre.lower())

#     for ciudad in ciudades:
#         nombre_ciudad = quitar_tildes(ciudad[0].lower())

#         if nombre_ciudad == nombre:
#             return ciudad

#     return None


# def distancia(ciudad1, ciudad2):

#     lat1 = math.radians(ciudad1[1])
#     lon1 = math.radians(ciudad1[2])

#     lat2 = math.radians(ciudad2[1])
#     lon2 = math.radians(ciudad2[2])

#     R = 6371

#     diferencia_lat = lat2 - lat1
#     diferencia_lon = lon2 - lon1

#     a = (
#         math.sin(diferencia_lat / 2) ** 2
#         + math.cos(lat1)
#         * math.cos(lat2)
#         * math.sin(diferencia_lon / 2) ** 2
#     )

#     c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

#     return R * c


# nombre1 = input("Ingrese la primera ciudad: ")
# nombre2 = input("Ingrese la segunda ciudad: ")

# ciudad1 = buscar_ciudad(nombre1)
# ciudad2 = buscar_ciudad(nombre2)


# if ciudad1 and ciudad2:

#     resultado = distancia(ciudad1, ciudad2)

#     print(f"La distancia aproximada es: {resultado:.2f} km")

# else:
#     print("Una o ambas ciudades no existen.")

#  #ejercicios14

# estudiantes = [
#     ("Ana", 85),
#     ("Carlos", 72),
#     ("Sofia", 95),
#     ("Luis", 85),
#     ("Marta", 91)
# ]

# estudiantes.sort(key=lambda estudiante: (-estudiante[1], estudiante[0]))

# print(estudiantes)

# ejercicios15

# movimientos = [
#     ("deposito", 500000),
#     ("retiro", 120000),
#     ("deposito", 250000),
#     ("retiro", 80000),
#     ("deposito", 100000)
# ]

# total_depositado = 0
# total_retirado = 0
# mayor_deposito = 0
# mayor_retiro = 0
# cantidad_depositos = 0
# cantidad_retiros = 0

# for tipo, valor in movimientos:

#     if tipo == "deposito":
#         total_depositado += valor
#         cantidad_depositos += 1

#         if valor > mayor_deposito:
#             mayor_deposito = valor

#     elif tipo == "retiro":
#         total_retirado += valor
#         cantidad_retiros += 1

#         if valor > mayor_retiro:
#             mayor_retiro = valor


# saldo_final = total_depositado - total_retirado

# print("Total depositado:", total_depositado)
# print("Total retirado:", total_retirado)
# print("Saldo final:", saldo_final)
# print("Mayor depósito:", mayor_deposito)
# print("Mayor retiro:", mayor_retiro)
# print("Cantidad de depósitos:", cantidad_depositos)
# print("Cantidad de retiros:", cantidad_retiros)

# ejercicios16

# notas = {
#     "Ana": [85, 90, 78],
#     "Carlos": [70, 65, 80],
#     "Sofia": [95, 92, 98],
#     "Luis": [60, 75, 68]
# }

# promedios = {}

# for estudiante, calificaciones in notas.items():
#     promedio = sum(calificaciones) / len(calificaciones)
#     promedios[estudiante] = promedio

# print("Promedios:")

# for estudiante, promedio in promedios.items():
#     print(f"{estudiante}: {promedio:.2f}")


# Estudiante con promedio más alto
# mayor = max(promedios, key=promedios.get)

# Estudiante con promedio más bajo
# menor = min(promedios, key=promedios.get)


# Estudiantes aprobados
# aprobados = {
#     estudiante: promedio
#     for estudiante, promedio in promedios.items()
#     if promedio >= 60
# }


# cantidad_aprobados = len(aprobados)
# cantidad_reprobados = len(promedios) - cantidad_aprobados


# print("\nPromedio más alto:")
# print(mayor, promedios[mayor])

# print("\nPromedio más bajo:")
# print(menor, promedios[menor])

# print("\nEstudiantes aprobados:")
# print(aprobados)


# print("\nCantidad de aprobados:", cantidad_aprobados)
# print("Cantidad de reprobados:", cantidad_reprobados)

# ejercicios17

# inventario = {
#     "A001": {"nombre": "Teclado", "precio": 85000, "stock": 10},
#     "A002": {"nombre": "Mouse", "precio": 45000, "stock": 25},
#     "A003": {"nombre": "Monitor", "precio": 750000, "stock": 4},
#     "A004": {"nombre": "Webcam", "precio": 180000, "stock": 7}
# }


# while True:

#     print("\n===== INVENTARIO =====")
#     print("1. Consultar producto")
#     print("2. Actualizar stock")
#     print("3. Cambiar precio")
#     print("4. Mostrar productos con stock bajo")
#     print("5. Calcular valor total del inventario")
#     print("6. Agregar producto")
#     print("7. Salir")

#     opcion = input("Seleccione una opción: ")

#     if opcion == "1":

#         codigo = input("Ingrese el código: ")

#         if codigo in inventario:
#             producto = inventario[codigo]

#             print("\nCódigo:", codigo)
#             print("Nombre:", producto["nombre"])
#             print("Precio:", producto["precio"])
#             print("Stock:", producto["stock"])
#         else:
#             print("Producto no encontrado.")



#     elif opcion == "2":

#         codigo = input("Ingrese el código: ")

#         if codigo in inventario:
#             nuevo_stock = int(input("Ingrese el nuevo stock: "))
#             inventario[codigo]["stock"] = nuevo_stock
#             print("Stock actualizado correctamente.")
#         else:
#             print("Producto no encontrado.")


  
#     elif opcion == "3":

#         codigo = input("Ingrese el código: ")

#         if codigo in inventario:
#             nuevo_precio = float(input("Ingrese el nuevo precio: "))
#             inventario[codigo]["precio"] = nuevo_precio
#             print("Precio actualizado correctamente.")
#         else:
#             print("Producto no encontrado.")


#     elif opcion == "4":

#         print("\nProductos con stock bajo:")

#         encontrados = False

#         for codigo, producto in inventario.items():

#             if producto["stock"] < 5:
#                 print(
#                     codigo,
#                     "-",
#                     producto["nombre"],
#                     "- Stock:",
#                     producto["stock"]
#                 )
#                 encontrados = True

#         if not encontrados:
#             print("No hay productos con stock bajo.")


#     elif opcion == "5":

#         total = 0

#         for producto in inventario.values():
#             total += producto["precio"] * producto["stock"]

#         print("Valor total del inventario:", total)


  
#     elif opcion == "6":


#         codigo = input("Ingrese el código del nuevo producto: ")

#         if codigo in inventario:
#             print("Ese código ya existe.")
#         else:
#             nombre = input("Ingrese el nombre: ")
#             precio = float(input("Ingrese el precio: "))
#             stock = int(input("Ingrese el stock: "))

#             inventario[codigo] = {
#                 "nombre": nombre,
#                 "precio": precio,
#                 "stock": stock
#             }

#             print("Producto agregado correctamente.")


#     7. Salir
#     elif opcion == "7":

#         print("Programa terminado.")
#         break


#     else:
#         print("Opción no válida.")

# ejercicios18

# import string


# texto = input("Ingrese un texto: ")
# texto = texto.lower()
# texto = texto.translate(str.maketrans("", "", string.punctuation))
# palabras = texto.split()

# contador = {}

# for palabra in palabras:

#     if palabra in contador:
#         contador[palabra] += 1
#     else:
#         contador[palabra] = 1


# print("\nCantidad de veces que aparece cada palabra:")
# print(contador)



# mayor_frecuencia = max(contador.values())

# palabras_mas_frecuentes = [
#     palabra
#     for palabra, cantidad in contador.items()
#     if cantidad == mayor_frecuencia
# ]

# print("\nPalabra(s) más frecuente(s):")
# print(palabras_mas_frecuentes)

# print("Frecuencia:", mayor_frecuencia)

# una_sola_vez = [
#     palabra
#     for palabra, cantidad in contador.items()
#     if cantidad == 1
# ]

# print("\nPalabras que aparecen una sola vez:")
# print(una_sola_vez)


# ordenadas = sorted(
#     contador.items(),
#     key=lambda elemento: elemento[1],
#     reverse=True
# )

# print("\nPalabras ordenadas por frecuencia:")

# for palabra, cantidad in ordenadas:
#     print(palabra, ":", cantidad)

# ejercicios19

# ventas = [
#     {"vendedor": "Ana", "producto": "Laptop", "cantidad": 2, "total": 5000000},
#     {"vendedor": "Luis", "producto": "Mouse", "cantidad": 5, "total": 225000},
#     {"vendedor": "Ana", "producto": "Monitor", "cantidad": 3, "total": 2250000},
#     {"vendedor": "Carlos", "producto": "Laptop", "cantidad": 1, "total": 2500000},
#     {"vendedor": "Luis", "producto": "Teclado", "cantidad": 4, "total": 340000}
# ]



# ventas_vendedores = {}

# for venta in ventas:
#     vendedor = venta["vendedor"]
#     total = venta["total"]

#     if vendedor in ventas_vendedores:
#         ventas_vendedores[vendedor] += total
#     else:
#         ventas_vendedores[vendedor] = total


# print("Total vendido por cada vendedor:")

# for vendedor, total in ventas_vendedores.items():
#     print(vendedor, ":", total)



# cantidad_total = 0

# for venta in ventas:
#     cantidad_total += venta["cantidad"]

# print("\nCantidad total de productos vendidos:", cantidad_total)


# ingresos_productos = {}

# for venta in ventas:
#     producto = venta["producto"]
#     total = venta["total"]

#     if producto in ingresos_productos:
#         ingresos_productos[producto] += total
#     else:
#         ingresos_productos[producto] = total


# producto_mayor = max(ingresos_productos, key=ingresos_productos.get)

# print("\nProducto que generó mayores ingresos:")
# print(producto_mayor, ":", ingresos_productos[producto_mayor])



# vendedor_mayor = max(ventas_vendedores, key=ventas_vendedores.get)

# print("\nVendedor con mayores ventas:")
# print(vendedor_mayor, ":", ventas_vendedores[vendedor_mayor])



# total_ventas = sum(venta["total"] for venta in ventas)
# promedio = total_ventas / len(ventas)

# print("\nPromedio de valor por venta:", promedio)



# ventas_agrupadas = {}

# for venta in ventas:
#     vendedor = venta["vendedor"]

#     if vendedor not in ventas_agrupadas:
#         ventas_agrupadas[vendedor] = []

#     ventas_agrupadas[vendedor].append(venta)


# print("\nVentas agrupadas por vendedor:")

# for vendedor, lista_ventas in ventas_agrupadas.items():
#     print(vendedor, ":")
#     for venta in lista_ventas:
#         print("   ", venta)

# ejercicios20

# estudiantes = {
#     "E001": {
#         "nombre": "Ana",
#         "cursos": {
#             "Python": 90,
#             "Bases de Datos": 85,
#             "Inglés": 92
#         }
#     },
#     "E002": {
#         "nombre": "Carlos",
#         "cursos": {
#             "Python": 75,
#             "Bases de Datos": 80,
#             "Inglés": 70
#         }
#     }
# }

# id_nuevo = "E003"
# nombre_nuevo = "Laura"
# estudiantes[id_nuevo] = {"nombre": nombre_nuevo, "cursos": {}}

# estudiantes["E003"]["cursos"]["Python"] = 95
# estudiantes["E003"]["cursos"]["Bases de Datos"] = 88

# estudiantes["E002"]["cursos"]["Python"] = 80

# id_buscar = "E001"
# notas = estudiantes[id_buscar]["cursos"].values()
# promedio_estudiante = sum(notas) / len(notas)
# print("Promedio de", estudiantes[id_buscar]["nombre"], ":", promedio_estudiante)

# mejor_promedio = 0
# mejor_estudiante = ""

# for cod, datos in estudiantes.items():
#     if len(datos["cursos"]) > 0:
#         prom = sum(datos["cursos"].values()) / len(datos["cursos"])
#         if prom > mejor_promedio:
#             mejor_promedio = prom
#             mejor_estudiante = datos["nombre"]

# print("Estudiante con mejor promedio:", mejor_estudiante, "con", mejor_promedio)

# curso_buscar = "Python"
# mejor_nota = -1
# mejor_del_curso = ""

# for cod, datos in estudiantes.items():
#     if curso_buscar in datos["cursos"]:
#         nota = datos["cursos"][curso_buscar]
#         if nota > mejor_nota:
#             mejor_nota = nota
#             mejor_del_curso = datos["nombre"]

# print("Mejor en", curso_buscar, ":", mejor_del_curso, "con nota de", mejor_nota)

# print("Estudiantes que aprobaron todos sus cursos:")
# for cod, datos in estudiantes.items():
#     aprobo_todo = True
#     for nota in datos["cursos"].values():
#         if nota < 60:
#             aprobo_todo = False
#             break
#     if aprobo_todo and len(datos["cursos"]) > 0:
#         print("-", datos["nombre"])

# print("\n--- REPORTE GENERAL ---")
# for cod, datos in estudiantes.items():
#     if len(datos["cursos"]) > 0:
#         prom = sum(datos["cursos"].values()) / len(datos["cursos"])
#     else:
#         prom = 0
#     print("ID:", cod, "| Nombre:", datos["nombre"], "| Cursos:", datos["cursos"], "| Promedio:", prom)