
otro = 0
Pasados=[]
calificaciones=[]
while otro!=1:
    
    Datos=input(f"Ingresa nombre del estudiante y calificacion o 1 Para salir \n Ejem Ana 8 9 10 \n :")
    if Datos!="1":
        data=Datos.split()
        calificaciones = list(map(int, data[1:]))
        prom = sum(calificaciones) / len(calificaciones)
        
        print(f"{prom}")
        if prom>=7:
          Pasados.append(data) 
        
    else:
        otro=1
        break
    
print(f"{Pasados}")


