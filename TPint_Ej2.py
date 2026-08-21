#Ejercicio 2 — “Acceso al Campus y Menú Seguro”/Objetivo: Login con intentos + menú de acciones con validación estricta.
usuario = "alumno"
contraseña = "python123"
print("Bienvenido al campus virtual. Para accesar, indique las siguientes informaciones (recuerde que sólo tiene tres intentos)")
for n in range(3):
    inf_1 = input("Por favor, ingrese su usuario: ")
    inf_2 = input("Por favor, ingrese su contraseña: ")
    if inf_1 == usuario and inf_2 == contraseña:
        break
else:
    print("El número de tentativas ha superado el máximo. Por precaución, la cuenta ha sido bloqueada.")
    exit() # Busqué en internet, para bloquear la segunda parte del codigo.
opcion = 0
while opcion != 4:
    print("Menu principal del campus")
    print("1. Ver estado de inscripción")
    print("2. Cambiar clave")
    print("3. Mostrar mensaje motivacional")
    print("4. Salir")
    dato = input("Por favor, seleccionar alguna de las opciones mostradas: ")
#Validacion del input para menu
    if not dato.isdigit():
        print("-----------------------------------")
        print("Debe ingresar un valor válido (1-4)") 
        print("-----------------------------------")
        continue
    opcion = int(dato) 
    if 1 > opcion or opcion > 4:
        print("-----------------------------------")
        print("Debe ingresar un valor válido (1-4)") 
        print("-----------------------------------")
#Para seleccionar cada opcion en el menu
    elif opcion == 1:
        print("-----------------")
        print("Estado: Inscripto")
        print("-----------------")
    elif opcion == 2:
        contraseña_nueva = input("Por favor, ingrese una nueva contrsaeña (mínimo 6 caracteres): ")
        if len(contraseña_nueva) < 6:
            print("----------------------------------------------------")
            print("La nueva contraseña debe tener al menos 6 caracteres")
            print("----------------------------------------------------")
        else: 
            confirmacion = input("Confirme la nueva clave: ")
            if confirmacion == contraseña_nueva:
                contraseña = contraseña_nueva
                print("------------------------------")
                print("Contraseña alterada con éxito.")
                print("------------------------------")
            else:
                print("----------------------------------------")
                print("Las contraseñas ingresadas no coinciden.")
                print("----------------------------------------")
    elif opcion == 3:
        print("-----------------------------------")
        print("Haz hoy lo que tu futuro agradecerá")
        print("-----------------------------------")
    elif opcion == 4:
        print("-------------------")
        print("Saliendo del campus")
        print("-------------------")

