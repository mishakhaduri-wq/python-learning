pin = "1234"
attempts = 3
balance = 500

while attempts > 0:
    user_pin = input("Enter pin: ")
    if user_pin == pin:
        print("Access granted")

        while True:
            choice = input("Choose operation: 1. balance  2. amount  3. deposit  4. exit: ")
            if  choice == "1":
                print(f"Your balance is {balance}")
            elif choice == "2":
                
                  amount = int(input("Enter your money: "))
                  if amount > balance:
                    print("Not enough balance")
                  elif amount % 10 == 0 and amount > 0:
                    balance -= amount
                    print(f"Your balance is {balance}")
                  
                  else:
                    print("Enter only 10 multipliers") 

            elif choice == "3":
                deposit = int(input("Enter deposit 5 multiplires only: "))
                if deposit % 5 == 0 and deposit > 0:
                    balance += deposit
                    print(f"Your new balance is {balance}")
                else:
                    print("Incorrect deposit, use 5 multipliers")
            elif choice == "4":
                print("Goodbye!")
                break
            else:
                print("Incorrect choice, try again")
        break
    else:
        attempts -= 1
        if attempts > 0:
            print(f"Incorrect, you have {attempts} attempts left")
if attempts == 0:
    print("Card blocked")
