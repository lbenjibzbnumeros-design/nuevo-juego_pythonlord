numeros = [0, 1, 2.88, -3, 4.0, 5, 6, -7.9, 8, 9, -10.9, 11, -12.78, 13.45, 14, 15, -16, 17, 18, 19, 20]
positivos = []
negativos = []
pares = []
inpares = []
decimales = []
for num in numeros:
    
    if num > 0:
        positivos.append(num)   
    elif num < 0:
        negativos.append(num)
    if num % 2 == 0:
        pares.append(num)
    elif num % 2 == 1: 
        inpares.append(num)
    if num % 1 != 0:
        decimales.append(num)
print(positivos)
print(negativos)
print(pares)
print(inpares)
print(decimales)




       