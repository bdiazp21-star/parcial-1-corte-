productos = []

while True:
    nombre = input("Ingrese el nombre del producto (fin para terminar): ")
    if nombre == "fin":
        break
    precio = float(input("Ingrese el precio del producto: "))
    productos.append({"nombre": nombre, "precio": precio})

def total_productos(lista):
    return len(lista)

def precio_promedio(lista):
    s = 0
    for p in lista:
        s += p["precio"]
    return s / len(lista)

def producto_mas_caro(lista):
    m = lista[0]
    for p in lista:
        if p["precio"] > m["precio"]:
            m = p
    return m
def producto_mas_barato(lista):
    m = lista[0]
    for p in lista:
        if p["precio"] < m["precio"]:
            m = p
    return m
print("\nREPORTE")
print("Total:", total_productos(productos))
print("Promedio:", precio_promedio(productos))
caro = producto_mas_caro(productos)
barato = producto_mas_barato(productos)
print("Más caro:", caro["nombre"], caro["precio"])
print("Más barato:", barato["nombre"], barato["precio"])
print("\nOrdenados (mayor a menor):")
orden = sorted(productos, key=lambda x: x["precio"], reverse=True)
for p in orden:
    print(p["nombre"], p["precio"])