#Ejercicio 3 (Alta) — “Agenda de Turnos con Nombres (sin listas)”/
lunes_1 = ""
lunes_2 = ""
lunes_3 = ""
lunes_4 = ""
martes_1 = ""
martes_2 = ""
martes_3 = ""
nombre_op = input("Por favor, indique el nombre del operador: ").strip()
while True:
    if not nombre_op.isalpha():
        nombre_op = input("Por favor, indique un nombre válido del operador: ")
    else:
        break
opcion = 0
while opcion != 5:
    print("------------------------------")
    print("Menú")
    print("1. Reservar turno.")
    print("2. Cancelar turno (por nombre).")
    print("3. Ver agenda del día.")
    print("4. Ver resumen general.")
    print("5. Cerrar sistema.")
    print("------------------------------")
    entrada = input("Por favor, seleccione del menú la opción correspondiente (1-5): ")
    if not entrada.isdigit():
        print("Por favor, seleccione una número válido (1-5) correspondiente al menu.")
    else:
        opcion = int(entrada)
        if opcion > 5 or opcion < 1: 
            print("Por favor, seleccione una número válido (1-5) correspondiente al menu.")
        elif opcion == 1: 
            dia = input("Por favor, seleccinar Lunes (1) o Martes (2): ")
            if not dia.isdigit():
                print("Por favor, indique una entrada válida: Lunes (1) o Martes (2).")
            else:
                dia = int(dia)
                if dia != 1 and dia != 2:
                    print("Por favor, indique una entrada válida: Lunes (1) o Martes (2).")
                else: 
                    nombre_pac = input("Por favor, indique el nombre del paciente: ").strip()
                    if not nombre_pac.isalpha():
                            print("Por favor ingrese un nombre válido")
                    else:
                        if dia == 1:
                            if nombre_pac == lunes_1 or nombre_pac == lunes_2 or nombre_pac == lunes_3 or nombre_pac == lunes_4:
                                print("El paciente ya tiene agendado un turno para el día Lunes.")
                            elif lunes_1 == "":
                                lunes_1 = nombre_pac
                                print("Se le ha asignado el primer turno del día Lunes.")
                            elif lunes_2 == "":
                                lunes_2 = nombre_pac
                                print("Se le ha asignado el segundo turno del día Lunes.")
                            elif lunes_3 == "":
                                lunes_3 = nombre_pac
                                print("Se le ha asignado el tercer turno del día Lunes.")
                            elif lunes_4 == "":
                                lunes_4 = nombre_pac
                                print("Se le ha asignado el cuarto turno del día Lunes.")
                        else:
                            if nombre_pac == martes_1 or nombre_pac == martes_2 or nombre_pac == martes_3:
                                print("El paciente ya tiene agendado un turno para el día Martes.")
                            elif martes_1 == "":
                                martes_1 = nombre_pac
                                print("Se le ha asignado el primer turno del día Martes.")
                            elif martes_2 == "":
                                martes_2 = nombre_pac
                                print("Se le ha asignado el segundo turno del día Martes.")
                            elif martes_3 == "":
                                martes_3 = nombre_pac
                                print("Se le ha asignado el tercer turno del día Martes.")
        elif opcion == 2:
            turno_a_cancelar = input("Por favor, indique a cuál dia corresponde el turno que desea cancelar, Lunes (1) o Martes (2): ")
            if not turno_a_cancelar.isdigit():
                print("Por favor, indique una entrada válida: Lunes (1) o Martes (2).")
            else: 
                turno_a_cancelar = int(turno_a_cancelar)
                if turno_a_cancelar != 1 or turno_a_cancelar != 2:
                    print("Por favor, indique una entrada válida: Lunes (1) o Martes (2).")
                else:
                    nombre_pac = input("Por favor, indique el nombre del paciente: ").strip()
                    if not nombre_pac.isalpha():
                        print("Por favor ingrese un nombre válido")
                    else:
                        if turno_a_cancelar == 1:
                            if nombre_pac == lunes_1:
                                lunes_1 = ""
                                print("Su turno ha sido cancelado con éxito. Lamentamos que no pueda asistir.")
                            elif nombre_pac == lunes_2:
                                lunes_2 = ""
                                print("Su turno ha sido cancelado con éxito. Lamentamos que no pueda asistir.")
                            elif nombre_pac == lunes_3:
                                lunes_3 = ""
                                print("Su turno ha sido cancelado con éxito. Lamentamos que no pueda asistir.")
                            elif nombre_pac == lunes_4:
                                lunes_4 = ""
                                print("Su turno ha sido cancelado con éxito. Lamentamos que no pueda asistir.")
                            else:
                                print("El paciente no tiene agendado un turno para el día Lunes.")
                        if turno_a_cancelar == 2:
                            if nombre_pac == martes_1:
                                martes_1 = ""
                                print("Su turno ha sido cancelado con éxito. Lamentamos que no pueda asistir.")
                            elif nombre_pac == martes_2:
                                martes_2 = ""
                                print("Su turno ha sido cancelado con éxito. Lamentamos que no pueda asistir.")
                            elif nombre_pac == martes_3:
                                martes_3 = ""
                                print("Su turno ha sido cancelado con éxito. Lamentamos que no pueda asistir.")
                            else:
                                print("El paciente no tiene agendado un turno para el día Martes.")
        elif opcion == 3:
            dia_agenda = input("Por favor, seleccinar el dia que desea ver, Lunes (1) o Martes (2): ")
            if not dia_agenda.isdigit():
                print("Por favor, indique una entrada válida: Lunes (1) o Martes (2).")
            else:
                dia_agenda = int(dia_agenda)
                if dia_agenda != 1 and dia_agenda != 2: 
                    print("Por favor, indique una entrada válida: Lunes (1) o Martes (2).")
                else: 
                    if dia_agenda == 1:
                        if lunes_1 == "":
                            lunes_1 = "libre"
                        if lunes_2 == "":
                            lunes_2 = "libre"
                        if lunes_3 == "":
                            lunes_3 = "libre"
                        if lunes_4 == "":
                            lunes_4 = "libre"
                        print("Agenda de turnos correspondiente al día Lunes.")
                        print(f"Turno 1: {lunes_1}")
                        print(f"Turno 2: {lunes_2}")
                        print(f"Turno 3: {lunes_3}")
                        print(f"Turno 4: {lunes_4}")
                    if dia_agenda == 2:
                        if martes_1 == "":
                            martes_1 = "libre"
                        if martes_2 == "":
                            martes_2 = "libre"
                        if martes_3 == "":
                            martes_3 = "libre"
                        print("Agenda de turnos correspondiente al día Martes.")
                        print(f"Turno 1: {martes_1}")
                        print(f"Turno 2: {martes_2}")
                        print(f"Turno 3: {martes_3}")
        elif opcion == 4:
            turnos_oc_lun = 0
            turnos_oc_mar = 0
            if lunes_1 != "":
                turnos_oc_lun += 1
            if lunes_2 != "":
                turnos_oc_lun += 1
            if lunes_3 != "":
                turnos_oc_lun += 1
            if lunes_4 != "":
                turnos_oc_lun += 1
            turnos_lib_lun = 4 - turnos_oc_lun
            if martes_1 != "":
                turnos_oc_mar += 1
            if martes_2 != "":
                turnos_oc_mar += 1
            if martes_3 != "":
                turnos_oc_mar += 1
            turnos_lib_mar = 3 - turnos_oc_mar  
            print("---------------------------------")
            print("RESUMEN GENERAL DE TURNOS POR DÍA")
            print("---------------------------------")
            print(f"El dia Lunes actualmente tiene {turnos_oc_lun} turnos ocupados y {turnos_lib_lun} vacantes.")
            print(f"El dia Martes actualmente tiene {turnos_oc_mar} turnos ocupados y {turnos_lib_mar} vacantes.")
            if turnos_oc_lun > turnos_oc_mar:
                print("El día lunes tiene más turnos ocuapdos que el día Martes.")
            elif turnos_oc_lun == turnos_oc_mar:
                print("Ambos días tienen la misma cantidad de turnos ocupados.")
            else:
                print("El día Martes tiene más turnos ocuapdos que el día Lunes.")