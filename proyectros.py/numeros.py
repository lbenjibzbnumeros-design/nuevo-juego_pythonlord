numeros = []
while True:
    dato = input("Escribe números (escribe 'fin' para terminar): ")
    if dato == 'fin':
        break
    num = float(dato)
    numeros.append(num)
    numeros.sort()
    print("Ordenados:", numeros)