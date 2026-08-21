#Ejercicio 5 — “Escape Room:"La Arena del Gladiador"
print("Bienvenido al combate en La Arena del Gladiador")
nombre_glad = input("Por favor, indique el nombre de su Gladiador(a): ").strip()
#Validación del nombre: solo letras 
while True:
    if not nombre_glad.isalpha():
        print("Error: Sólo se permiten letras.")
        nombre_glad = input("Por favor, indique el nombre de su Gladiador(a): ").strip()
    else:
        break 
#Variables iniciales
vida_glad = 100
vida_ene = 100
pociones_vida = 3
dano_at_pes = 15
dano_ene = 12
turno_glad = True
#Condiciones de repetición del juego 
while vida_glad > 0 and vida_ene > 0:
    print("------------------------------------ Estado Actual-------------------------------------------------")
    print(f"Vida del Gladiador: {vida_glad} - Vida del Enemigo: {vida_ene} - Pociones de Vida: {pociones_vida}")
    print("---------------------------------------------------------------------------------------------------")
    print("                                     Menú de Juego                                                 ")
    print("---------------------------------------------------------------------------------------------------")
    print("(1)_Ataque Pesado")
    print("(2)_Ráfaga Veloz")
    print("(3)_Curar")
    opcion = input("Por favor, elija alguna de las opciones del Menú: ")
    if opcion.isdigit():
        opcion = int(opcion)
        if opcion == 1: 
            if vida_ene < 20:
                dano_at_pes = float(dano_at_pes)
                dano_at_pes = dano_at_pes * 1.5
                vida_ene -= dano_at_pes 
                print(f"¡Atacaste al enemigo por {dano_at_pes} puntos de daño!")
                vida_glad -= dano_ene
                print("------------------------------------------")
                print("El enemigo te atacó por 12 puntos de daño!")
                print("------------------------------------------")
                print(".............NUEVO COMBATE................")
            else:
                vida_ene -= dano_at_pes 
                print(f"¡Atacaste al enemigo por {dano_at_pes} puntos de daño!")
                vida_glad -= dano_ene
                print("------------------------------------------")
                print("El enemigo te atacó por 12 puntos de daño!")
                print("------------------------------------------")
                print(".............NUEVO COMBATE................")
            pass             
        elif opcion == 2:
            for i in range(1, 4):
                vida_ene -= 5
                print("Golpe conectado por 5 puntos de daño!")
            vida_glad -= dano_ene
            print("------------------------------------------")
            print("El enemigo te atacó por 12 puntos de daño!")
            print("------------------------------------------")
            print(".............NUEVO COMBATE................")
            pass
        elif opcion == 3:
            if pociones_vida > 0:
                vida_glad += 30
                pociones_vida -= 1
                vida_glad -= dano_ene
                print("Has usado una de las Pociones de Vida, ganas 30 puntos de vida.")
                print("------------------------------------------")
                print("El enemigo te atacó por 12 puntos de daño!")
                print("------------------------------------------")
                print(".............NUEVO COMBATE................")
            else: 
                print("No quedan pociones")
                vida_glad -= dano_ene
                print("------------------------------------------")
                print("El enemigo te atacó por 12 puntos de daño!")
                print("------------------------------------------")
                print(".............NUEVO COMBATE................")
            pass
        else:
            print("---------------------------------------------")
            print("Error, debe elegir un valor válido (1, 2 o 3)")
            print("---------------------------------------------")
            pass #??
    else:
        print("---------------------------------------------")
        print("Error, debe elegir un valor válido (1, 2 o 3)")
        print("---------------------------------------------")
        pass #??
if vida_glad > 0:
    print(f" VICTORIA! {nombre_glad} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")






