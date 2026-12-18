#1
frutas = [
    {"nombre": "manzana ", "color": "roja"},
    {"nombre": "banana", "color": "amarilla"},
    {"nombre": "pera", "color": "amarilla"},
    {"nombre": "naranja", "color": "naranja"},
    {"nombre": "kiwi", "color": "marron y verde"},
    {"nombre": "uva", "color": "violeta o verde"},
    {"nombre": "sandia", "color": "verde y roja"},
]
v1=int(input("de que fruta queres saber el color 1,2,3 o 4  "))
v2=v1-1
print(f"la {frutas[v2]["nombre"]} es de color  {frutas[v2]["color"]} años\n")

#2
v3 = 0
while v3 <= 4:
    print(v3)
    v3 += 1
print(" ")

#2.1
total = 0
while True:
    v4 = int(input("Ingresa un número  "))
    if v4 < 0:
        break  
    total= total+ v4
print("La suma de todos los números es ", total)

#3
cadena = input("Ingresa una cadena de texto: ")
print("La primera ", cadena[0])
print("La última ", cadena[-1])

#4
frutas = ["manzana", "banana", "pera", "naranja", "kiwi", "uva", "sandía"]
v5=int(input("ingresa un numero y te dare unaa fruta 1,2,3, 4, 5, 6 o 7 "))
v6=v5-1
print(frutas[v6])

#5  
for fruta in frutas:
    print(fruta)
print ("")

#5.1
v7 = input("¿Que fruta crees que falta? ")
frutas.append(v7)
print("")

#5.2
f1 = input("Escribe el nombre de una fruta: ")
if f1 in frutas:
    print(f"'{f1}' está en la lista.")
else:
    print(f"'{f1}' no está en la lista.")
print("")

#6
v8 = input("Ingresa números separados por comas: ")
n1 = [int(n) for n in v8.split(",")]
for n2 in n1:
    if n2 % 2 == 0:
        print(f"{n2} es PAR")
    else:
        print(f"{n2} es IMPAR")
print("")
 
#7
v9 = input("Ingresa una frase ")
v11 = 0
for v10 in v9:
    if v10 == 'a':
        v11 = v11+1
print(f"A aparece {v11} veces.\n")

#8
nombres = []
while True:
    nombre = input("Ingresa un nombre ")
    if nombre.lower() == "fin":
        break
    nombres.append(nombre)
nombres.sort()
print("Aqui estan todos los nombres que inngresaste ordanados de manera alfabetica ")
for n in nombres:
    print(n)
contador = sum(1 for n in nombres if n[0].lower() in ['a', 'A'])
print(f" Hay {contador} nombres que empiezan con A.")
n2 = input("\nIngresa un nombre ")
if n2 in nombres:
    print(f"'{n2}' Si está en la lista.")
else:
    print(f"'{n2}' No está en la lista.")

