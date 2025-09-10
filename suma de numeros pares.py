entrada = input("Ingresa la lista Ejemplo: 1 2 3 4 \n:")
lista = entrada.split()
resul = 0

for num in lista:
    num = int(num)
    if num % 2 == 0:
        resul = resul + num

print(f"Suma de los números pares: {resul}")