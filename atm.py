correct_pin = "1234"
attempts = 3
balance = 500

while attempts > 0:
    user_pin = input("Enter your pin: ")

    if user_pin == correct_pin:
        print("Acces granted")

        while balance > 0:
            amount = int(input("Enter your amount of money (0 for exit): "))
            if amount == 0:
                print("Thanks for using ATm")
                break
            elif amount > balance:
                print("Not enough balance")

            elif amount % 10 == 0 and amount > 0:
                balance -= amount
                print(f"Your balance is {balance} Gel ")
            else:
                print("Incorrect amount")
        if balance == 0:
            print("Your balance is 0, take your card")
            break

    else:
        attempts -= 1
        if attempts > 0:
            print(f"Incorect pin, you have {attempts} attempts left")
if attempts == 0:
    print("Not enough attempts, card is blocked")
