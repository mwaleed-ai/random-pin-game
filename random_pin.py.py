pin=int(input("Enter a 4-digit pin: "))
import random
random_number=random.randint(1000,9999)
if len(str(pin))==4:
    if pin==random_number:
        print("Access Granted")
    else:
        print("Access Denied")
        print(f"The correct pin is {random_number}")
else:
    print("Please enter 4-digits PIN")