game_map = [
    list("############"),
    list("#....##...##"),
    list("####.##.####"),
    list("####....####"),
    list("#....####..#"),
    list("#.#######.##"),
    list("#..........#"),
    list("############")
]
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

draw_map(game_map,player_y , player_x)
move = input("")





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
        
       
        
while move != "q":
    player_x , player_y = move_player(move , player_x , player_y , game_map)
    draw_map(game_map, player_x ,player_y)

    move = input("")







