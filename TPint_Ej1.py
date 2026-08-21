#Ejericio1: Caja de Kiosco: Simular una compra con validaciones y cálculo de total.
nombre = input("Por favor, ingrese su nombre: ").strip() #para eliminar espacios
#Validación del nombre
while True:
    if not nombre.isalpha():
        nombre = input("Por favor, ingrese un nombre válido: ").strip()
    else:
        break
cant = input("Por favor, igrese la cantidad de prouctos a comprar: ").strip()
#Validación de la cantidad
while True:
    if not cant.isdigit():
        cant = input("Por favor, igrese un valor válido correspondiente a la cantidad de prouctos a comprar (nro. entero positivo): ")
    else:
        break
cant = int(cant)
costo_sin_desc = 0
costo_con_desc = 0
ahorro_tot = 0 #tal vez pueda calcularse como costo_sin_desc - costo_con_desc
for n in range(1, cant + 1):
    precio = input(f"Por favor, ingrese el precio correspondiente al producto {n}: ")
#Validación del precio 
    while True:
        if not precio.isdigit(): 
            precio = input(f"Por favor, ingrese un valor de precio válido (entero positivo mayor que 0) correspondiente al producto {n}: ")
        elif precio == "0":
            precio = input(f"Por favor, ingrese un valor de precio válido (entero positivo mayor que 0) correspondiente al producto {n}: ")
        else:
            break  
    precio = int(precio)
    costo_sin_desc += precio
    desc = input("Por favor, indicar si el producto tiene descuento (S/N): ").strip().upper()
#Validación del input del descuento 
    while True:
        if desc != "N" and desc != "S":
            desc = input("Por favor, indicar si el producto tiene descuento (S/N): ").strip().upper()
        else:
            break 
    if desc == "S":
        costo_con_desc += precio * 0.90
        ahorro_tot += precio * 0.10
    else: 
        costo_con_desc += precio
promedio = float(costo_sin_desc/cant)
print(f"Nombre del cliente: {nombre}")
print(f"Número de productos a comprar: {cant}")
print(f"El costo sin descuentos es de {costo_sin_desc}")
print(f"El costo con descuentos es de {costo_con_desc}")
print(f"El monto total ahorrado es de {ahorro_tot}")
print(f"El promedio por producto es de {promedio}")
#No conseguí imprimir la descripción para cada producto, indicado su precio y si tiene descuento 
                    

                    
                        
                    

                    


