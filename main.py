##COLOCAR VALORES ERRONEOS EN EL NUMERO DE OPERACIONES CUENTA COMO UNA OPERACION, PERO LOS VALORES ERRONEOS EN EL MENU NO CUENTAN COMO UNA OPERACION.
balance = 1000
i = 0
while True:
    try:
        numero_de_operaciones = int(input("Ingrese el numero de operaciones => "))
            
        if numero_de_operaciones < 0:
                print("Entrada no valida. Debe ingresar un numero positivo.")
                continue
        break
    except ValueError:
        print("Entrada no valida. Debe ingresar un numero entero.")

while i < numero_de_operaciones:

    print("1. Consultar saldo...")
    print("2. Depositar...")
    print("3. Retirar...")
    print("4. Salir...")

    try:
        option = int(input("Seleccione del menu => "))

        if option == 1:
            print(f"Saldo es igual a {balance}")

        elif option == 2:
            while True:
                try:
                    amount = int(input("Ingrese el valor a depositar..."))
                    if amount <= 0:
                        print("Entrada no valida. Debe ingresar un numero positivo.")
                    else:
                        balance += amount
                        print(f"Deposito exitoso, su nuevo saldo es de {balance}")
                        break
                except ValueError:
                    print("Entrada no valida. Debe ingresar un numero.")

        elif option == 3:
            while True:
                try:
                    amount = int(input("Ingrese el valor a retirar..."))
                    if amount <= 0:
                        print("Entrada no valida. Debe ingresar un numero positivo.")

                    elif amount > balance:
                        print(f"Fondos insuficientes... su saldo disponible es de {balance}")
                    else:
                        balance -= amount
                        print(f"Retiro exitoso, su nuevo saldo es de {balance}")
                        break
                except ValueError:
                    print("Entrada no valida. Debe ingresar un numero.")
    
        elif option == 4:
            print("Gracias por usar el cajero automatico...")
            break

        else:
            while True:
                print("Opcion no valida, seleccione entre 1 y 4.")
                break

        i += 1 

    except ValueError:
        print("Entrada no valida. Debe ingresar un numero.")