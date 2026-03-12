try:

    saldo = int(input("Ingrese su saldo inicial: "))

    
    monto = int(input("Ingrese el monto a retirar: "))

  
    if monto < 0:
        print("Error: No se permiten valores negativos")

    
    elif monto > saldo:
        print("Error: Fondos insuficientes")

    else:
        saldo_restante = saldo - monto
        print(f"Retiro exitoso. Su saldo restante es: {saldo_restante}")

except ValueError:
    
    print("Error: Debe ingresar un número válido")   