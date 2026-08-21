#“Ejercicio 4: Escape Room: La Bóveda”
#Variables iniciales
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
#Para cotabilizar el uso de la opción de forzar la cerradura (1)
tentativas_1_seguidas = 0
print("Bienvenido al Desafío Escape Room: La Bóveda")
nombre_agente = input("Por favor agente, díganos cuál es su nombre: ").strip()
while True:
    if not nombre_agente.isalpha():
        print("Por favor, ingrese un nombre válido")
        nombre_agente = input("Por favor agente, díganos cuál es su nombre: ").strip()
    else:
        break
#El juego continúa mientras: energia > 0, tiempo > 0, cerraduras_abiertas < 3 y no esté bloqueado por alarma. Para ello:
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not (alarma == True and tiempo <= 3): 
    print("--------------------------------------Estado actual---------------------------------------------------")
    print(f"Energia: {energia} - Tiempo: {tiempo} - Cerraduras Abiertas: {cerraduras_abiertas} - Alarma: {alarma}")
    print("------------------------------------------------------------------------------------------------------")
    print("                                Menu Principal de opciones                                            ")
    print("------------------------------------------------------------------------------------------------------")
    print("(1)_Forzar Cerradura")
    print("(2)_Hackear Panel")
    print("(3)_Descansar")
    opcion= input("Qué prefiere hacer? Por favor, elija una opción (1, 2 o 3): ")
#Para validar la opcion seleccionada :
    if opcion.isdigit():
        opcion = int(opcion)
        if opcion == 1:
            energia -= 20
            tiempo -= 2
            tentativas_1_seguidas += 1
            if tentativas_1_seguidas >= 3:
                alarma = True 
                print("--------------------------------------------------")
                print("La cerradura no se abrirá, has activado la alarma!")
                print("--------------------------------------------------")
            else:
                if energia < 40:
                    print("----------------------------------------------------")
                    print("Estado de energia < 40, riesgo de activar la alarma!")
                    print("----------------------------------------------------")
                while True:
                    eleccion_azar = input("En este caso tendrás que elegir un número (1, 2 o 3), si tienes suerte la cerradura tal vez se abra: ")
                    if not eleccion_azar.isdigit():
                        print("Por favor, debes elegir un número válido (1, 2 o 3).")
                    else:
                        eleccion_azar = int(eleccion_azar)
                        if eleccion_azar > 3 or eleccion_azar < 1:
                            print("Por favor, debes elegir un número válido (1, 2 o 3).")
                        elif eleccion_azar == 3:
                            alarma = True
                            print("------------------------------------------------------------")
                            print("El 3 es el número de la Mala Suerte, has activado la alarma!")
                            print("------------------------------------------------------------")
                            break
                        else:
                            print("-------------------------------------------------------")
                            print("Muy bien! Has conseguido forzar la cerradura con éxito!")
                            print("-------------------------------------------------------")
                            cerraduras_abiertas += 1
                            break 
                else:
                    print("-------------------------------------------------------") 
                    print("Muy bien! Has conseguido frozar la cerradura con éxito!")
                    print("-------------------------------------------------------") 
                    cerraduras_abiertas += 1
            pass 
        elif opcion == 2:
            energia -= 10
            tiempo -= 3
            tentativas_1_seguidas = 0
            print("-------------------------------------------------------------") 
            print("Será iniciado el proceso de Hackeo del sistema de cerraduras!")
            print("-------------------------------------------------------------")
            for i in range(1, 5):
                codigo_parcial += "A"
            print(f"Código paracial acumulado: {codigo_parcial}")
            if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
                cerraduras_abiertas += 1 
                print("-------------------------------------------------------------") 
                print("Muy bien! Has conseguido Hackear al sistema de forma exitosa!")
                print("-------------------------------------------------------------")
            else: 
                print("-------------------------------------------------------------------") 
                print("Buen intento, pero el código aún no es lo suficientemente completo.") 
                print("-------------------------------------------------------------------")
            pass
        elif opcion == 3:
            tentativas_1_seguidas = 0
            energia += 15
            if energia > 100:
                energia = 100
            tiempo -= 1
            if alarma == True: 
                energia -= 10 
                print("-------------------------------------------------------------------")
                print("Al estar encendida la alarma se te descuentan 10 puntos de energía!")
                print("-------------------------------------------------------------------")
            pass
        else: 
            print("-----------------------------------------------------")
            print("Por favor, debes elegir una opción válida (1, 2 o 3).")
            print("-----------------------------------------------------")
    else:
        print("-----------------------------------------------------")
        print("Por favor, debes elegir una opción válida (1, 2 o 3).")
if cerraduras_abiertas == 3:
    print("Felicitaciones! Has logrado abrir las cerraduras, puedes escapar!")
elif alarma == True and tiempo <= 3:
    print("Has perdido! El sistema ha sido bloqueado debido a la activación de la alarma")
elif tiempo <= 0 or energia <= 0:
    print("Has perdido! Consumiste todo el tiempo y energía")

