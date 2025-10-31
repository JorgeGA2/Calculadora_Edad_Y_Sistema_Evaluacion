def calcular_edad():
    print("***** CALCULADORA DE EDAD *****")
    while True:
        fecha_nac = input("Ingrese su fecha de nacimiento (DD-MM-AAAA): ")
        
        if fecha_nac == "":
            print("La fecha no puede estar vacia.")
            continue

        if fecha_nac[2] != "-" or fecha_nac[5] != "-":
            print("Formato incorrecto. Use DD-MM-AAAA")
            continue

        dia = fecha_nac[0] + fecha_nac[1]
        mes = fecha_nac[3] + fecha_nac[4]
        año = fecha_nac[6] + fecha_nac[7] + fecha_nac[8] + fecha_nac[9]

        dia = int(dia)
        mes = int(mes)
        año = int(año)

        if año <= 1900:
            print("El año debe ser mayor a 1900.")
            continue

        if mes < 1 or mes > 12:
            print("Mes invalido.")
            continue

        dias_por_mes = {
            1: 31, 2: 28, 3: 31, 4: 30, 5: 31, 6: 30,
            7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31
        }

        max_dias = dias_por_mes[mes]
        if dia < 1 or dia > max_dias:
            print("Dia invalido para el mes indicado.")
            continue

        print("Ahora ingrese la fecha actual para calcular la edad.")

        d_actual = input("Dia actual (1-31): ")
        m_actual = input("Mes actual (1-12): ")
        a_actual = input("Año actual: ")

        if d_actual == "" or m_actual == "" or a_actual == "":
            print("No puede dejar campos vacios.")
            continue

        d_actual = int(d_actual)
        m_actual = int(m_actual)
        a_actual = int(a_actual)

        if a_actual < año:
            print("La fecha actual no puede ser antes del nacimiento.")
            continue

        edad = a_actual - año

        if m_actual < mes or (m_actual == mes and d_actual < dia):
            edad = edad - 1  # Aun no cumple años este año

        print(f"Edad actual: {edad} años")
        break

calcular_edad()