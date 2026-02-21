while True:
    user_input = input("Please enter a whole number: ")
    try:
        # 1. Try to convert the string to an integer
        num = int(user_input)
        
        # 2. If successful, break the loop
        break 
    except ValueError:
        # 3. If it fails, print a message and the loop starts over
        print(f"{user_input} is not a valid number. Try again!")

print(f"Success! You entered: {num}")
print("Now we will check if the given number is Prime or not")

counter = 0
if num < 2:
    print("It is not a prime number")
elif num == 2:
    print("It is a prime number")
else:
    for i in range(1,num):
        if num % i == 0:
            counter += 1
        else:
            pass
    if counter > 2:
        print(" the given number is prime!)")  
