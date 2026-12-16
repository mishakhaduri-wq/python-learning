secret_number = 7
number = int(input("Please enter a number: "))
while number !=  secret_number:
  if number > secret_number:
    print("smaller")
  else:
    print("higher")

  number = int(input("Please enter a number: "))
  
    
print("Congrats, you got it")