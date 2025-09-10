Empleados={"A001":{"nombre":"Alex","Edad":23,"salario":8500.00,"Habilidades":["Python", "SQL"]},
           "A002":{"nombre":"Luis","Edad":'40',"salario":"5500.00","Habilidades":['Java', 'AWS']},
           "A003":{"nombre":"Juan","Edad":55,"salario":9500.00,"Habilidades":['Python', 'Docker', 'Kubernetes']},
           "A004":{"nombre":"Pepe","Edad":33,"salario":8700.00,"Habilidades":['C#', 'Azure']},
           "A005":{"nombre":"Mari","Edad":34,"salario":7500.00,"Habilidades":["Python", "SQL"]}
           }

for Id in Empleados:
    print(f"\nEmpleado {Id}")
    for Campo, valor in Empleados[Id].items():
        if Campo=="Edad":
            valor=int(valor)
        if Campo=="salario":
            valor=float(valor)
        print(f"{Campo}:{type(valor).__name__} {valor}")


total_salarios = 0

for datos_empleado in Empleados.values():
    salario = datos_empleado.get('salario', 0)
    total_salarios += float(salario)

promedio= total_salarios / len(Empleados)
print(f"\nSalario promedio: ${promedio:.2f}")

Habilidad= "Python"
Empleados_Habilidad=[]

for datos in Empleados.values():
    if Habilidad in datos.get('Habilidades',[]):
        Empleados_Habilidad.append(datos['nombre'])

print(f"\nEmpleados con habilidades en {Habilidad}: {Empleados_Habilidad}\n\n")

grupos_edad = {
    "<30": [],
    "30-40": [], 
    ">40": [] 
}

for datos_edad in Empleados.values():
    print(datos_edad)
    Edad = datos_edad.get('Edad', 0)
    Edad=int(Edad)
    nombre = datos_edad.get('nombre')

    if Edad < 30:
        grupos_edad["<30"].append(nombre) 
    elif 30 <= Edad <= 40: 
        grupos_edad["30-40"].append(nombre)

        grupos_edad[">40"].append(nombre) 


for rango, nombres in grupos_edad.items():
    print(f"  {rango}: {nombres}")
    