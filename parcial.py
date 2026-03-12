numero = int(input("Ingrese un número entero positivo: "))

tabla_mas_larga = 0

for i in range(1, numero + 1):
    print(f"\nTabla del {i}")
    
    contador = 0  
    
    for j in range(1, 11):  
        resultado = i * j
        print(f"{i} x {j} = {resultado}")
        contador += 1
    
    
    if contador > tabla_mas_larga:
        tabla_mas_larga = contador

print(f"\nLa tabla más larga generada tiene {tabla_mas_larga} operaciones.")

