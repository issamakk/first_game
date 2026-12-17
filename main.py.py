name = input("Enter your name: ")

player = {"name": name , "hp": 30 , "attack": 5 , "Gold":0 ,  "inventory": []  }


def show_stat(player):
    print("Name:", player["name"])
    print("HP:" , player["hp"])
    print("Attack:" , player["attack"])
    print("GOLD:", player["Gold"])
    if player["inventory"] == []:
        print("Inventory empty")
    else:
        print("Inverntory", player["inventory"])
    
show_stat(player)