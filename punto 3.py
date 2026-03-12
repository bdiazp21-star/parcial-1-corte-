def analizar_numeros(*args, **kwargs):
    """
  
    """
    mostrar_pares = kwargs.get("mostrar_pares", False)
    mostrar_impares = kwargs.get("mostrar_impares", True)

    pares = []
    impares = []

    for num in args:
        if num % 2 == 0:
            pares.append(num)
        else:
            impares.append(num)

    if mostrar_pares:
        print(f"Números pares: {pares} (Total: {len(pares)})")


    if mostrar_impares:
        print(f"Números impares: {impares} (Total: {len(impares)})")

analizar_numeros(1, 2,3,4, 5,6, mostrar_pares=True)