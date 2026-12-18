import random
game_map = [
    list("############"),
    list("#....##.E$##"),
    list("####.##.####"),
    list("####....####"),
    list("#....####.$#"),
    list("#.#######.##"),
    list("#..........#"),
    list("############")
]

name = input("Enter your name: ")
player = {"name": name, "hp": 30, "attack": 5, "Gold": 0, "inventory": []}

player_x = 1
player_y = 1


def draw_map(game_map, player_x, player_y):
    for y in range(len(game_map)):
        line = ""
        for x in range(len(game_map[y])):
            if x == player_x and y == player_y:
                line += "P"
            else:
                line += game_map[y][x]
        print(line)


def move_player(move, player_x, player_y, game_map):
    new_x = player_x
    new_y = player_y

    if move == "w":
        new_y -= 1
    elif move == "s":
        new_y += 1
    elif move == "a":
        new_x -= 1
    elif move == "d":
        new_x += 1

    if game_map[new_y][new_x] == "#":
        return player_x, player_y
    return new_x, new_y


def show_stat(player):
    print("Name:", player["name"])
    print("HP:", player["hp"])
    print("Attack:", player["attack"])
    print("GOLD:", player["Gold"])
    if player["inventory"] == []:
        print("Inventory empty")
    else:
        print("Inventory", player["inventory"])


def check_pickup(game_map ,player_x ,player_y, player):
    if game_map[player_y][player_x] == "$":
        game_map[player_y][player_x] = "."
        player["Gold"]+=10
        print("You found 10 gold!!")
def fight(enemy, player):
    while enemy["hp"] > 0 and player["hp"] > 0:
        damage = random.randint(1,5)
        enemy["hp"] = enemy["hp"] - player["attack"]
        print("the enemy hit you for ",enemy["hp"])
        player["hp"] = player["hp"] - damage
      





def enemy_check(game_map , player_x, player_y, player):
    if game_map[player_y][player_x] == "E":
        enemy = {"hp": 10 , "attack": 3}
        print("An enemy has appeared!!")
        fight(enemy,player)





draw_map(game_map, player_x, player_y)
show_stat(player)
move = input("Move (w/a/s/d, q to quit): ").lower()

while move != "q":
    player_x, player_y = move_player(move, player_x, player_y, game_map)
    check_pickup(game_map , player_x ,player_y ,player)
    enemy_check(game_map, player_x ,player_y, player)
    draw_map(game_map, player_x, player_y)
    show_stat(player)
    move = input("Move (w/a/s/d, q to quit): ").lower()
    







