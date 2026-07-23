import random

target = random.randint(1,100)
print(target)

while True:
    
    userchoice = (input("guess the target or quit :"))
    if(userchoice == "quit"):
        break
        
    userchoice = int(input("guess the target "))
    if(userchoice == target):
        print("success : correct guess")
        break
    elif(userchoice < target):
        print("wrong guess : take a bigger number ")
    else:
        print("wrong guess : take a smaller number ")
        
        
print("----GAME OVER----")
        