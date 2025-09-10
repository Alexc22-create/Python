# --- Datos de Entrada ---
# Definimos el diccionario de empleados con datos iniciales.
# Se incluyen inconsistencias a propósito: edades y salarios como texto, y claves con mayúsculas ('Edad', 'Salario').
empleados = {
    "A001": {"nombre": "Elizabeth", "edad": 29, "salario": 85000.0, "habilidades": ["Python", "SQL"]},
    "A002": {"nombre": "Luis", "edad": "32", "salario": 92000.0, "habilidades": ["Java", "AWS"]},
    "A003": {"nombre": "Marta", "edad": 41, "Salario": "105000.50", "habilidades": ['Python', 'Docker', 'Kubernetes']},
    "A004": {"nombre": "Carlos", "Edad": "35", "salario": 98000, "habilidades": ['C#', 'Azure']},
    "A005": {"nombre": "Ana", "edad": 25, "salario": "75000", "habilidades": ["Go", "SQL"]}
}

# --- 1. Identificación y 2. Corrección de Tipos de Datos ---
print("--- Procesando y Corrigiendo Datos de Empleados ---") # Imprime un título para la sección.

# Iteramos a través de cada empleado usando su ID y sus datos. El método .items() nos da ambos.
for id_empleado, datos_empleado in empleados.items():
    print(f"\nEmpleado {id_empleado}:") # Imprime el ID de cada empleado para separar la información.

    # Verificamos y corregimos la clave y el tipo de dato para 'edad'.
    if 'Edad' in datos_empleado: # Si la clave es 'Edad' (con mayúscula)...
        datos_empleado['edad'] = datos_empleado.pop('Edad') # ...la renombramos a 'edad' en minúsculas.
    
    if isinstance(datos_empleado.get('edad'), str): # Si el valor de 'edad' es un string...
        datos_empleado['edad'] = int(datos_empleado['edad']) # ...lo convertimos a un número entero (int).

    # Verificamos y corregimos la clave y el tipo de dato para 'salario'.
    if 'Salario' in datos_empleado: # Si la clave es 'Salario' (con mayúscula)...
        datos_empleado['salario'] = datos_empleado.pop('Salario') # ...la renombramos a 'salario' en minúsculas.
    
    if isinstance(datos_empleado.get('salario'), str): # Si el valor de 'salario' es un string...
        datos_empleado['salario'] = float(datos_empleado['salario']) # ...lo convertimos a un número flotante (float).

    # Una vez corregidos los datos, iteramos sobre los campos para mostrar su tipo y valor.
    for campo, valor in datos_empleado.items():
        tipo_dato = type(valor).__name__ # Obtenemos el nombre del tipo de dato (ej. 'str', 'int').
        print(f"  {campo} ({tipo_dato}): {valor}") # Imprimimos el resultado con el formato solicitado.


# --- 3. Cálculo de Salario Promedio ---
print("\n\n--- Cálculos Estadísticos ---") # Imprime un título para la nueva sección.

total_salarios = 0 # Inicializamos una variable para sumar todos los salarios.
# Iteramos sobre los datos de cada empleado en el diccionario.
for datos_empleado in empleados.values():
    total_salarios += datos_empleado.get('salario', 0) # Sumamos el salario de cada empleado al total. .get('salario', 0) evita errores si falta la clave.

promedio_salarios = total_salarios / len(empleados) # Calculamos el promedio dividiendo el total entre el número de empleados.
print(f"Salario promedio: ${promedio_salarios:,.2f}") # Imprimimos el promedio formateado como moneda.


# --- 4. Filtrar Empleados por Habilidad Específica ---
tecnologia_buscada = "Python" # Definimos la habilidad que queremos encontrar.
empleados_con_habilidad = [] # Creamos una lista vacía para guardar los nombres de quienes la tienen.

# Iteramos sobre los datos de cada empleado.
for datos_empleado in empleados.values():
    # Usamos .get('habilidades', []) para obtener la lista de habilidades de forma segura.
    if tecnologia_buscada in datos_empleado.get('habilidades', []):
        # Si la tecnología buscada está en la lista de habilidades del empleado...
        empleados_con_habilidad.append(datos_empleado['nombre']) # ...añadimos su nombre a nuestra lista.

print(f"Empleados que saben {tecnologia_buscada}: {empleados_con_habilidad}") # Imprimimos el resultado.


# --- 5. Agrupar Empleados por Rangos de Edad ---
print("\n--- Grupos por Edad ---") # Título para la sección de agrupación por edad.

# Creamos diccionarios para almacenar los nombres de los empleados en cada rango de edad.
grupos_edad = {
    "<30": [], # Lista para menores de 30.
    "30-40": [], # Lista para empleados entre 30 y 40 años.
    ">40": [] # Lista para mayores de 40.
}

# Iteramos sobre los datos de cada empleado.
for datos_empleado in empleados.values():
    edad = datos_empleado.get('edad', 0) # Obtenemos la edad del empleado de forma segura.
    nombre = datos_empleado.get('nombre') # Obtenemos el nombre del empleado.

    if edad < 30: # Si la edad es menor a 30...
        grupos_edad["<30"].append(nombre) # ...lo añadimos a la lista correspondiente.
    elif 30 <= edad <= 40: # Si la edad está entre 30 y 40 (inclusive)...
        grupos_edad["30-40"].append(nombre) # ...lo añadimos a la lista de ese rango.
    else: # Si no cumple ninguna de las condiciones anteriores (es mayor de 40)...
        grupos_edad[">40"].append(nombre) # ...lo añadimos a la lista de mayores de 40.

# Iteramos sobre los grupos de edad ya formados para imprimirlos.
for rango, nombres in grupos_edad.items():
    print(f"  {rango}: {nombres}") # Imprimimos cada rango de edad y la lista de nombres.