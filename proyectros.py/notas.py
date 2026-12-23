notas = [1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5]
aprobados = []
reprobados = []
exelentes = []
for nota in notas:
    if nota < 3.0:
        reprobados.append(nota)
    elif nota > 4.0:
        exelentes.append(nota)
    else:
        aprobados.append(nota)
print("exelentes:", exelentes)
print("aprobados:", aprobados)
print("reprobados:", reprobados)