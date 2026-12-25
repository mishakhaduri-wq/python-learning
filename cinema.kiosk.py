print("Cinema Ticket Kiosk")
seats = 20
ticket_price = 15
total_revenue = 0

while True:
    choice = input("Please choose number: 1. Buy ticket  2. Statistics  3. Close: ")

    if choice == "1":
        if seats == 0:
            print("sorry all tickets are sold out")
            continue
        while True:
            try:
                count = int(input("How many tickets do you want to buy?: "))
                if count <= 0:
                    print("Please enter a positive number (at least 1 )")
                elif count <= seats:
                    break
                else:
                    print(f"Sorry, only {seats} seats are available")
            except ValueError:
                print("Invalid input, enter a number")
                    
            
            
        while True:
            is_student = input("Are you a student? yes/no: ").lower().strip()
            if is_student == "yes":
                price = ticket_price - 3
                break
            elif is_student == "no":
                price = ticket_price
                break
            else:
                print("Please type yes or no")

        total_cost = price * count
        total_paid = 0
        while total_paid < total_cost:
            
            try:
                
                paid = int(
                    input(
                        f"Total cost is {total_cost} Gel, Enter payment: 5, 10 or 20 banknotes only: "
                    )
                )
                if paid == 5 or paid == 10 or paid == 20:
                    total_paid += paid

                    if total_paid < total_cost:
                        print(
                            f"Not enough money, you need {total_cost - total_paid} more GEL"
                        )

                else:
                    print("Pay only with 5, 10, 20 banknotes")
            except ValueError:
                print("Please enter numbers: 5, 10, 20 banknotes only")
                
                
        if total_paid > total_cost:
            print(f"Here is your change {total_paid - total_cost} Gel")

        print("Payment complete, enjoy the movie")
        seats -= count
        total_revenue += total_cost


    elif choice == "2":
        print(f"Statistics:\nSeats = {seats}\nTotal revenie = {total_revenue}")

    elif choice == "3":
        print("Clossing box office.")
        break
    else:
        print("Incorrect! enter only 1, 2, 3 ")
