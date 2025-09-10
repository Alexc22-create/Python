entrada = input("Ingresa el texto \n:")
lista = entrada.split()

contador = {} 

for palabra in lista:
    if palabra in contador:
        contador[palabra] += 1
    else:
        contador[palabra] = 1


for palabra, cantidad in contador.items():
    print(f"{palabra}: {cantidad}")
