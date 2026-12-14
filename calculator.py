try:
    a = float(input("დაწერეთ პირველი რიცხვი: "))
    b = float(input("დაწერეთ მეორე რიცხვი: "))
    op = input("ოპერაცია (+, -, *, /): ").strip()
    match op:
        case "+":
            print(a + b)
        case "-":
            print(a - b)
        case "*":
            print(a * b)
        case "/":
            print(a/b)
        case _:
            print("არასწორი ოპერაცია")
except ValueError:
    print("შეცდომა: შეიყვანეთ მხოლოდ რიცხვები!")
except ZeroDivisionError:
    print("შეცდომა: ნულზე გაყოფა შეუძლებელია!")