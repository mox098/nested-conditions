print("select your ride: ")
print("1. bike")
print("2. car")

choice=int(input("enter your option" ) )

if( choice==1):
    print("what type of bike?")
    print("1.Scooty\n")
    print("2.Scooter\n")
    choice2=int(input("enter your option2" ) )
    if choice2==1:  
        print("you chose Scooty")
    else:
        print("you selected a scooter")
elif( choice==2):
    print("what type of car?")
    print("1.Tesla\n")
    print("2.KIA\n")
    choice3=int(input("enter your option2" ) )
    if choice3==1:  
        print("you chose Tesla")
    else:
        print("you selected a KIA")
else:
    print("wrong choice!")