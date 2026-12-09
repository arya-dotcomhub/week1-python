attempts = 0
while (attempts <5):
    password = input("Enter the password: ")
    attempts +=  1
    if attempts == 3:
     print("correct password on attempt 3!")
     break