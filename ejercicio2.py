diccionario = {}
for i in range(0, 5, 1):
    clave = input("ingrese clave: ")
    valor = input("ingrese valor: ")
    diccionario[clave] = valor
for x, y in diccionario.items():
    print(f"{x}: {y}")
busqueda = input("ingrese una clave a buscar: ")
if busqueda in diccionario:
    print(f"la clave existe y este es su valor: {diccionario[busqueda]}")