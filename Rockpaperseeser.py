import random
ch =['rock','paper','scissor']
while True:
    comp=random.choice(ch)
    user=input("Write rock , paper or scissor :  ")
    if user==comp:
        print("It's tie")
    elif (user=="rock"and comp=="scissor") or (user=="paper"and comp=="rock") or (user=="scissor"and comp=="paper") :
        print("You thrill it!")
    else:
        print("computer wins")
        print(comp) 
    c=input("do you wanna to play again y/n : ")
    if c.lower=="n":
        break