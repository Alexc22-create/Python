nombre = input("Cual es tu nombre? : ")
edad = input("Cual es tu edad: ")


edad = int(edad)
if edad % 2 == 0:
        print("Edad par")
else:
        print("Edad impar")


print(f"Hola {nombre} tienes {edad} años")


