balance = 1000

while True:

            print("1. Consultar saldo...")
            print("2. Depositar...")
            print("3. Retirar...")
            print("4. Salir...")

            option = int(input("Seleccione del menu => "))

            if option == 1:
                print(f"Saldo es igual a {balance}")
            elif option == 2:
                amount = int(input("Ingrese el valor a depositar..."))
                balance += amount
                print(f"Deposito exitoso, su nuevo saldo es de {balance}")
            elif option == 3:
                amount = int(input("Ingrese el valor a retirar..."))
                if amount > balance:
                    print("Fondos insuficientes...")
                else:
                    balance -= amount
                    print(f"Retiro exitoso, su nuevo saldo es de...{balance}")

            elif option == 4:
                    print("Gracias por usar el cajero automatico...")       
                    break



