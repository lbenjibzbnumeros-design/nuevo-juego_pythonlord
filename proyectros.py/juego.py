from PIL import Image

nombre = input("hola cual es tu nombre: ")
apellido = input("y cuales son tus apellidos: ")
print("Hola", nombre, apellido)

oye = input("quieres ser mi amigo ")
if oye in ["si", "ok", "claro"]:   
    print("hola nuevo amigo")
else:
    print("ok no eres mi amigo")

ko = input("quieres abrir el mapa ")
if ko in ["si", "claro", "s", "SI", "Si", "ok", "bueno", "dale"]:
    mapa = Image.open("mapa.png")
    mapa.show()
else:
    print("ok no abrimos el mapa")