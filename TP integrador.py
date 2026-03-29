#TP INTEGRADOR REPETIVAS , CONDICIONALES Y SECUENCIALES
import random
while True:
    opcion = int(input("Seleccione un Ejercicio o presione 0 para salir: "))
    if opcion == 0:
        print("Gracias por usar el programa")
        break
    match opcion : 
        case 1:
            #EJERCICIO 1 "CAJA DEL KIOSCO"
            nombre_cliente = input("Ingrese su nombre: ")
            while not nombre_cliente.isalpha() :
                print("El nombre debe contener solo letras y sin espacios")
                nombre_cliente = input("Ingrese su nombre: ")

            cantidad_productos = input("Ingrese la cantidad de productos: ")
            while not cantidad_productos.isdigit() or int( cantidad_productos) <= 0:
                print("La cantidad debe ser un número entero y debe ser mayor a 0")
                cantidad_productos = input("Ingrese la cantidad de productos: ")

            cantidad_productos = int(cantidad_productos)

            total_sin = 0
            total_con = 0
            detalle_productos = ""

            for i in range(cantidad_productos):
                precio = input(f"Ingrese el precio del producto {i + 1}: ")
                while not precio.isdigit():
                    print("El precio debe ser un número entero")
                    precio = input(f"Ingrese el precio del producto {i + 1}: ")
                precio = int(precio)
                total_sin += precio
                descuento = input(f"El producto  {i + 1} tiene descuento ? (s/n): ")
                while descuento != "s" and descuento != "S" and descuento != "n" and descuento != "N":
                    print("La respuesta debe ser 's' o 'n'")
                    descuento = input(f"El producto  {i + 1} tiene descuento ? (s/n): ")
                if descuento == "s" or descuento == "S":
                    precio_final = precio * 0.9
                else:
                    precio_final = precio

                total_con += precio_final
                ahorro_total = total_sin - total_con
                promedio = float(total_con / cantidad_productos)
                detalle_productos += f"Producto {i + 1} - Precio: ${precio}  Descuento (S/N): {descuento}\n"

            print(f"""
            ---------------------------------------------
            Cliente: {nombre_cliente}
            Cantidad de productos: {cantidad_productos}
            {detalle_productos}
            Total sin descuento: ${total_sin}
            Total con descuento: ${total_con:.2f}
            Ahorro: ${ahorro_total:.2f}
            Promedio por producto: ${promedio:.2f}
            ---------------------------------------------
            """)
        case 2:
            #Ejercicio 2 - Acceso al campus y Menu Seguro

            usuario_correcto = "alumno"
            clave_correcta = "python123"

            intentos = 1
            acceso_concedido = False

            while intentos <= 3:
                print(f"Intento {intentos} / 3")
                usuario_ingresado = input("Ingrese su usuario: ")
                clave_ingresada = input("Ingrese su clave: ")

                if usuario_ingresado == usuario_correcto and clave_ingresada == clave_correcta:
                    print("Acceso concedido")
                    acceso_concedido = True
                    break
                else:
                    print("Acceso denegado")
                    intentos += 1

            if not acceso_concedido:
                print("Cuenta bloqueada.")
            else: 
                while True:
                    print("""
                    ----Menú de Acceso----
                    1. Ver estado de inscripción
                    2. Cambiar Clave
                    3. Mostrar mensaje motivacional
                    4. Salir
                    ----------------------
                    """)
                    opcion = input("Seleccione una opcion: ")
                    if not opcion.isdigit():
                        print("Error: ingrese un numero válido")
                        continue
                    opcion_int = int(opcion)
                    if opcion_int < 1 or opcion_int > 4:
                        print("Error: opción fuera de rango")
                        continue
                    if opcion_int == 1:
                        print("Estado: Inscripto")
        
                    elif opcion_int == 2:
                        while True: 
                            nueva_clave = input("Ingrese nueva clave (mínimo 6 caracteres) o 'v' para volver: ")
                            
                            if nueva_clave == "v":
                                break
                            if len(nueva_clave) < 6:
                                print("Error: la clave debe tener al menos 6 caracteres")
                                continue
                            else:
                                confirmacion = input("Confirme su nueva clave: ")
                                if confirmacion != nueva_clave:
                                    print("Error: las claves no coinciden")
                                    continue
                                else:
                                    print("Clave cambiada con exito")
                                    break
        
                    elif opcion_int == 3:
                        print("Mensaje: 'El éxito es la suma de pequeños esfuerzos repetidos día tras día.'")
        
                    elif opcion_int == 4:
                        print("Cerrando sesión... ¡Hasta luego!")
                        break
        case 3:
            #Ejercicio 3 - Agenda de turnos con nombres (sin listas)
            #Dias de la semana y turnos -----------------------------------------------------------------------
            lu_1 = ""
            lu_2 = ""
            lu_3 = ""
            lu_4 = ""
            mar_1 = ""
            mar_2 = ""
            mar_3 = ""   
            #Ingreso del operador y validacion de solo letras ---------------------------------------------------
            operador = input("Ingrese el nombre del operador: ")
            while not operador.isalpha():
                print("El nombre debe contener solo letras y sin espacios")
                operador = input("Ingrese su nombre: ")
            print(f"\nBienvenido al sistema {operador}")
            #Bucle menu ------------------------------------------------------------------------------------------
            while True:
                print("""
                -------------------------
                1. Reservar turno.
                2. Cancelar turno.
                3. Ver agenda del dia.
                4. Ver resumen general.
                5. Cerrar el sistema.
                -------------------------
                """)
                opcion = input("Seleccione una opcion: ")
                if not opcion.isdigit():
                    print("Error: ingrese un numero valido")
                    continue
                opcion_int = int(opcion)
                if opcion_int < 1 or opcion_int > 5:
                    print("Error: opcion fuera de rango")
                    continue
            #Reservar turno-----------------------------------------------------------------------------------------
                if opcion_int == 1: 
                    dia_elegido = input("Elija el dia. 1 = Lunes, 2 = Martes : ")
                    if dia_elegido == "1" or dia_elegido == "2":
                        paciente = input("Ingrese el nombre del paciente: ")
                        while not paciente.isalpha():
                            print("El nombre debe contener solo letras y sin espacios")
                            paciente = input("Ingrese el nombre del paciente: ")
                        if dia_elegido == "1":
                            if paciente == lu_1 or paciente == lu_2 or paciente == lu_3 or paciente == lu_4:
                                print(f"Error {paciente} ya tiene un turno asignado el Lunes")
                            elif lu_1 == "":
                                lu_1 = paciente
                                print(f"Turno para {paciente} reservado con exito")
                            elif lu_2 == "":
                                lu_2 = paciente
                                print(f"Turno para {paciente} reservado con exito")
                            elif lu_3 == "":
                                lu_3 = paciente
                                print(f"Turno para {paciente} reservado con exito")
                            elif lu_4 == "":
                                lu_4 = paciente
                                print(f"Turno para {paciente} reservado con exito")
                            else:
                                print("No hay turnos disponibles para el Lunes")
                        elif dia_elegido == "2":
                            if paciente == mar_1 or paciente == mar_2 or paciente == mar_3:
                                print(f"Error {paciente} ya tiene un turno asignado el Martes")
                            elif mar_1 == "":
                                mar_1 = paciente
                                print(f"Turno para {paciente} reservado con exito")
                            elif mar_2 == "":
                                mar_2 = paciente
                                print(f"Turno para {paciente} reservado con exito")
                            elif mar_3 == "":
                                mar_3 = paciente
                                print(f"Turno para {paciente} reservado con exito")
                            else:
                                print("No hay turnos disponibles para el Martes")
                    else: 
                        print("Error: Dia invalido")
            #Cancelar turno ---------------------------------------------------------------------------------------------------
                elif opcion_int == 2: 
                    dia_elegido = input("Elija el dia. 1 = Lunes, 2 = Martes : ")
                    paciente = input("Ingrese el nombre del paciente: ")
                    while not paciente.isalpha():
                        print("El nombre debe contener solo letras y sin espacios")
                        paciente = input("Ingrese el nombre del paciente: ")
                    encontrado = False
                    if dia_elegido == "1" or dia_elegido == "2":
                        if dia_elegido == "1":
                            if paciente == lu_1 or paciente == lu_2 or paciente == lu_3 or paciente == lu_4:
                                encontrado = True
                                confirmar = input(f"Seguro que desea cancelar el turno de {paciente} (S/N): ").lower()
                                if confirmar == "s":
                                    if paciente == lu_1:
                                        lu_1 = ""
                                    elif paciente == lu_2:
                                        lu_2 = ""
                                    elif paciente == lu_3:
                                        lu_3 = ""
                                    elif paciente == lu_4:
                                        lu_4 = ""
                                    print(f"Turno para {paciente} cancelado con exito")
                                else: 
                                    print(f"Cancelacion de turno para {paciente} abortada")
                            else:
                                print(f"Error {paciente} no tiene un turno asignado el Lunes")
                        elif dia_elegido == "2":
                            if paciente == mar_1 or paciente == mar_2 or paciente == mar_3:
                                encontrado = True
                                confirmar = input(f"Seguro que desea cancelar el turno de {paciente} (S/N): ").lower()
                                if confirmar == "s":
                                    if paciente == mar_1:
                                        mar_1 = ""
                                    elif paciente == mar_2:
                                        mar_2 = ""
                                    elif paciente == mar_3:
                                        mar_3 = ""
                                    print(f"Turno para {paciente} cancelado con exito")
                    if not encontrado:
                        print(f"Error {paciente} no tiene un turno asignado")
            #Ver agenda del dia -------------------------------------------------------------------------------------------------
                elif opcion_int == 3:
                    dia = input("Ver agenda de (1 = Lunes, 2 = Martes): ")
                    while dia != "1" and dia != "2":
                        print("Error: Dia invalido")
                        dia = input("Ver agenda de (1 = Lunes, 2 = Martes): ")
                    if dia == "1":
                        print(f"1. {lu_1 if lu_1 else '(libre)'}\n2. {lu_2 if lu_2 else '(libre)'}\n3. {lu_3 if lu_3 else '(libre)'}\n4. {lu_4 if lu_4 else '(libre)'}")
                    elif dia == "2":
                        print(f"1. {mar_1 if mar_1 else '(libre)'}\n2. {mar_2 if mar_2 else '(libre)'}\n3. {mar_3 if mar_3 else '(libre)'}")
            #Ver resumen general ------------------------------------------------------------------------------------------------
                elif opcion_int == 4:
                    ocu_l = 0
                    if lu_1 != "":
                        ocu_l += 1
                    if lu_2 != "":
                        ocu_l += 1
                    if lu_3 != "":
                        ocu_l += 1
                    if lu_4 != "":
                        ocu_l += 1
                    ocu_m = 0
                    if mar_1 != "":
                        ocu_m += 1
                    if mar_2 != "":
                        ocu_m += 1
                    if mar_3 != "":
                        ocu_m += 1
                    print(f"Resumen general:\n- Lunes: {ocu_l} turnos ocupados. Turnos libres {4 - ocu_l}\n- Martes: {ocu_m} turnos ocupados. Turnos libres {3 - ocu_m}")
                    if ocu_l > ocu_m:
                        print("El Lunes tiene mas turnos ocupados que el Martes")
                    elif ocu_l < ocu_m:
                        print("El Martes tiene mas turnos ocupados que el Lunes")
                    else:
                        print("El Lunes y el Martes tienen la misma cantidad de turnos ocupados")
            #Salir -------------------------------------------------------------------------------------------------------------
                elif opcion_int == 5:
                    print(f"Gracias por usar el sistema {operador} ")
                    break
        case 4:
            #Ejercicio 4 - "Escape room : La boveda"
        # 1. Variables iniciales
            energia = 100
            tiempo = 12
            cerraduras_abiertas = 0
            alarma = False
            codigo_parcial = ""
            forzar_seguidas = 0

            # Validación del nombre del agente
            nombre_agente = input("Ingrese el nombre del agente: ")
            while not nombre_agente.isalpha():
                print("Error: El nombre debe contener solo letras.")
                nombre_agente = input("Ingrese el nombre del agente: ")

            print(f"\n--- BIENVENIDO AGENTE {nombre_agente.upper()} A LA BÓVEDA ---")

            # 2. Bucle principal del juego
            # Se ejecuta mientras haya energía, tiempo, falten cerraduras y la alarma no bloquee el sistema
            while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
                
                # Regla de bloqueo por alarma (Fin inmediato si se cumple)
                if alarma == True and tiempo <= 3:
                    break
                    
                # Mostrar estado actual
                print(f"""
            ====================================
            ESTADO DEL AGENTE: {nombre_agente.upper()}
            Energía: {energia} | Tiempo: {tiempo}
            Cerraduras abiertas: {cerraduras_abiertas}/3
            Alarma activada: {'SÍ' if alarma else 'NO'}
            Código parcial: '{codigo_parcial}'
            ====================================""")
                
                print("1. Forzar cerradura (-20 energía, -2 tiempo)")
                print("2. Hackear panel (-10 energía, -3 tiempo)")
                print("3. Descansar (+15 energía, -1 tiempo)")
                
                opcion = input("Elija su acción: ")
                
                # Validación de la opción del menú
                while not opcion.isdigit() or not (1 <= int(opcion) <= 3):
                    print("Error: Ingrese un número válido (1, 2 o 3).")
                    opcion = input("Elija su acción: ")
                    
                opc_int = int(opcion)
                
                # ----------------------------------------------------
                # OPCIÓN 1: FORZAR CERRADURA
                # ----------------------------------------------------
                if opc_int == 1:
                    energia -= 20
                    tiempo -= 2
                    forzar_seguidas += 1 
                    
                    print("\nIntentando forzar la cerradura...")
                    
                    # Validación de Anti-Spam (3 veces seguidas)
                    if forzar_seguidas == 3:
                        print("¡La cerradura se trabó por forzarla repetidamente! Se activa la alarma.")
                        alarma = True
                        
                    # Si no se trabó por spam, evaluamos el riesgo por baja energía
                    else:
                        if energia < 40:
                            print("ADVERTENCIA: ¡Poca energía! Riesgo de activar la alarma.")
                            riesgo = input("Elija un número del 1 al 3 para calibrar el pulso: ")
                            while not riesgo.isdigit() or not (1 <= int(riesgo) <= 3):
                                print("Error: Debe ser un número entre 1 y 3.")
                                riesgo = input("Elija un número del 1 al 3: ")
                            
                            if int(riesgo) == 3:
                                print("¡Hiciste un mal movimiento! La alarma se activa.")
                                alarma = True
                        
                        # Si pasó todas las pruebas y no saltó la alarma, abre la cerradura
                        if not alarma:
                            cerraduras_abiertas += 1
                            print("¡Éxito! Abriste 1 cerradura.")
                            
                # ----------------------------------------------------
                # OPCIÓN 2: HACKEAR PANEL
                # ----------------------------------------------------
                elif opc_int == 2:
                    energia -= 10
                    tiempo -= 3
                    forzar_seguidas = 0 # Rompe la racha de spam
                    
                    print("\nIniciando hackeo del panel...")
                    # Bucle for de 4 pasos
                    
                    for paso in range(1, 5):
                        letra_azar = chr(random.randint(65, 90))
                        print(f"Procesando nodo {paso}/4...")
                        codigo_parcial += letra_azar
                        
                    print(f"Progreso del código: '{codigo_parcial}'")
                    
                    # Validación de apertura por código
                    if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
                        cerraduras_abiertas += 1
                        print("¡El código alcanzó la longitud necesaria! Se abrió 1 cerradura.")
                        
                # ----------------------------------------------------
                # OPCIÓN 3: DESCANSAR
                # ----------------------------------------------------
                elif opc_int == 3:
                    forzar_seguidas = 0 # Rompe la racha de spam
                    tiempo -= 1
                    
                    # Recuperación de energía (Máximo 100)
                    energia += 15
                    if energia > 100:
                        energia = 100
                        
                    # Penalización si la alarma está encendida
                    if alarma:
                        print("\nDescansás con el sonido ensordecedor de la alarma...")
                        energia -= 10
                    else:
                        print("\nTe tomás un respiro para recuperar fuerzas.")
                        

            
            print("\n====================================")
            if cerraduras_abiertas >= 3:
                print(f"¡VICTORIA! El agente {nombre_agente.upper()} abrió la bóveda con éxito.")
            elif alarma and tiempo <= 3 and cerraduras_abiertas < 3:
                print("🚨 DERROTA: El sistema se bloqueó por la alarma con poco tiempo. 🚨")
            elif energia <= 0:
                print("💀 DERROTA: Te quedaste sin energía para continuar. 💀")
            elif tiempo <= 0:
                print("⏱️ DERROTA: Se te acabó el tiempo. La policía está en camino. ⏱️")
            print("====================================")
        
        case 5 : 
            #Ejercicio 5 Escape Room "La arena del gladiador"
            vida_gladiador = 100
            vida_enemigo = 100
            pociones = 3
            at_pesado = 15
            daño_enemigo = 12
            turno_gladiador = True
            print(f"--------------BIENVENIDO A LA ARENA -------------")
            nombre_gladiador = input("Nombre del gladiador: ")
            while not nombre_gladiador.isalpha():
                print("Error: Solo se permiten letras")
                nombre_gladiador = input("Nombre del gladiador: ")
            print(f"=== INICIO DEL COMBATE ===\n")

            while vida_gladiador > 0 and vida_enemigo > 0:
                print(f"{nombre_gladiador} (HP: {vida_gladiador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")
                if turno_gladiador: 
                    print(f"""
                    Elige una Accion :
                    1. Ataque pesado
                    2. Rafaga Veloz
                    3. Curar
                    """)
                    opcion = input("Seleccione una opcion: ")
                    while not opcion.isdigit() or not (1 <= int(opcion) <= 3):
                        print("Error: ingrese una opcion valida (1, 2 o 3)")
                        opcion = input("Seleccione una opcion: ")
                    
                    opcion_int = int(opcion)
                    
                    if opcion_int == 1:
                        daño_critico = at_pesado * 1.5
                        if vida_enemigo >= 20:
                            vida_enemigo -= at_pesado
                            print("El enemigo ha recibido un ataque pesado de 15 puntos de daño")
                        else:
                            vida_enemigo -= daño_critico
                            print("El enemigo ha recibido un ataque critico de 22.5 puntos de daño")
                        turno_gladiador = False
                    elif opcion_int == 2:
                        print("¡Inicias una rafaga de golpes!")
                        for i in range(3):
                            vida_enemigo -= 5
                            print(f">> Golpe conectado por 5 puntos de daño")
                        turno_gladiador = False
                    elif opcion_int == 3:
                        if pociones > 0:
                            vida_gladiador += 30
                            pociones -= 1
                            turno_gladiador = False
                            if vida_gladiador > 100:
                                vida_gladiador = 100
                        else:
                            print("No quedan pociones")
                            turno_gladiador = False
                if vida_enemigo > 0 and turno_gladiador == False:
                    print("\n===Turno del enemigo===")
                    vida_gladiador -= daño_enemigo
                    print("¡El enemigo te ataco por 12 puntos de daño!")
                    turno_gladiador = True
                print("\n===Nuevo turno===")
            
            if vida_gladiador > 0 and vida_enemigo <= 0:
                print(f"¡VICTORIA! {nombre_gladiador}, Has ganado la batalla.")
            elif vida_gladiador <= 0 and vida_enemigo > 0:
                print(f"!DERROTA! {nombre_gladiador}, Has caido en combate.")
