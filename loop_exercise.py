number = int(input("Please enter a number from 1 to 10: "))
while number > 10 or number < 1:
  number = int(input("Please enter a number from 1 to 10: "))
for i in range(1, 11):
  times = i * number
  print(f"{number} x {i} = {times}")
    
