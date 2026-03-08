import random
comp=random.randint(1,10)
while True:
    user=int(input("Enter any num 1-10 : "))
    if user==comp:
        print("You Thrill it! ")
        break
    else:
       print("You lost try again")