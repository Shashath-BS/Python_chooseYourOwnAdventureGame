print("Welcome! Adventurer")
name=input("What is your Name! ")
print("A spectular world awaits you",name)


op1=input("You open your eyes in a taven and you are alone you sense a movement in the distance, you can either hide from the uncertainty (Type hide) or walk towards it (Type walk). ").lower()
if op1=="hide":
    print("You hide from the noise and it appears to grow near as you see a huge troll from a broken window in the taven")
    op2=input("You are now in debate between going to fight the troll(Type fight) or flee from the troll(Type run)").lower()
    if op2=="fight":
        print("You are crushed by its gaint hands and you die")
        print("GAME OVER!")
    elif op2=="run":
        print("You manage to sneak past the troll and manage to run to a forest nearby")
    else:
        print("You have chosen an nonexisting option")

elif op1=="walk":
    print("you walk towards the noise and you found yourself before a gaint troll and it looks hungry what will you do")
    op3=input("you can fight it (Type fight) or you can run away (Type run):").lower()
    if op3=="fight":
        print("You are crushed by its gaint hands and you die")
        print("GAME OVER!")
    elif op3=="run":
        print("You manage to outrun the troll and find yourself in a forest")
    else:
        print("You have chosen an nonexisting option")

else:
    print("You have chosen an nonexisting option")