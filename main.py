import random

def attack(attacker, defender):
    dmg = random.randint(10, 25)

    if dmg >= 22:
        dmg *= 2
        print("CRITICAL HIT!!!")
    defender ["hp"] -= dmg
    print (f"{attacker ["name"]} hit {defender ["name"]} damage was {dmg} hp" )

def heal(target, amount = 20):
    target ["hp"] += amount
    if target ["hp"] > 100:
        target ["hp"] = 100
    print (f"{target ["name"]} health up for {amount}")  


P1 = {
    "name": "Mirfozil",
    "hp": 100 
}

P2 = {
    "name" : "Shadow",
    "hp": 100
}


while P1["hp"] > 0 and P2["hp"] > 0:
    print (f"{P1["name"]}: {P1["hp"]} ///// {P2 ["name"]}: {P2["hp"]} ")

    action = input("Do you want to attack? Type (1) or up your health? Type (2)")

    if action == "1":
        attack (P1, P2)
    elif action == "2":
        heal (P1)
    else:
        print("Missed")


    if P2 ["hp"] <= 0:
        print("Win! ")
        break


    choice = random.randint(1, 2)

    if choice == 1:
        attack(P2, P1)
    else:
        heal(P2)

    
    

    if P1 ["hp"] <= 0:
        print("Game Over! ")
        break




