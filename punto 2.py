def calcular_impuesto(valor, impuesto=19):
    """
   
    """
    total = valor + (valor * impuesto / 100)
    return total


total_general = 0

for i in range(3):
    precio = float(input(f"Ingrese el precio del producto {i+1}: "))
    
    precio_final = calcular_impuesto(precio)
    print(f"Precio con impuesto: {precio_final}")
    
    total_general += precio_final

print(f"\nTotal a pagar con impuestos: {total_general}")
