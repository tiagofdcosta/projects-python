                #ATM

balance = int(500)
personal_pin = 3333
attempt = 0

    #PIN
while attempt < 3:
    try:
        pin = int(input("Enter PIN: "))
    except ValueError:
        print("PIN must contain numbers only.")
        attempt += 1
        continue

    if pin == personal_pin:
        while True:
            opcion = input(
                "Choose operation:\n"
                "Withdraw = 1\n"
                "Deposit = 2\n"
                "Check balance = 3\n"
                "Exit = 4\n"
            )

            if opcion == "1":
                try:
                    withdraw = int(input("How much do you want to withdraw: "))
                except ValueError:
                    print("Enter a whole-number amount.")
                else:
                    if withdraw <= 0:
                        print("Enter a positive amount.")
                    elif withdraw > balance:
                        print("Insufficient balance.")
                    else:
                        balance -= withdraw
                        print(
                            f"Withdrawal of {withdraw} completed.\n"
                            f"Your current balance is: {balance} €"
                        )

            elif opcion == "2":
                try:
                    deposito = int(input("How much do you want to deposit: "))
                except ValueError:
                    print("Enter a whole-number amount.")
                else:
                    if deposito <= 0:
                        print("Enter a positive amount.")
                    else:
                        balance += deposito
                        print(
                            f"Deposit of {deposito} completed.\n"
                            f"Your current balance is: {balance} €"
                        )

            elif opcion == "3":
                print(f"Your current balance is: {balance} €")

            elif opcion == "4":
                print("Session ended.")
                break

            else:
                print("Invalid operation.")

            if opcion in ("1", "2", "3"):
                continuar = input("Do you want to continue? (Y/N): ").lower()

                if continuar == "n":
                    print("Session ended.")
                    break

                if continuar != "y":
                    print("Invalid response. The session continues.")

        break

    else:
        print("Incorrect PIN.")
        attempt += 1
else:
    print("Card blocked.")


