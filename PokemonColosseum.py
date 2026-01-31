import csv
import ast
import random
import math
from Pokemon.Pokemon import Pokemon
from Pokemon.tempCodeRunnerFile import Calculation 

# this function used to read the csv file and store each pokemon in an array separating by comma
def load_pokemon(filename):
    pokemon_list = []

    with open(filename, newline='') as csvfile:
        reader = csv.reader(csvfile)
        header = next(reader)  # skip header row

        for row in reader:
           
            name = row[0]
            ptype = row[1]
            hp = row[2]
            attack = row[3]
            defense = row[4]

            # reconstruct Moves field (because it has commas)
            moves = ""
            end_of_moves = False

            for s in row:
                if s.startswith('['):
                    end_of_moves = True
                    moves = s
                elif end_of_moves:
                    moves += ',' + s

                if end_of_moves and s.endswith(']'):
                    end_of_moves = False

            moves = ast.literal_eval(moves)  # string -> list

            p = Pokemon(name, ptype, hp, attack, defense, moves)
            pokemon_list.append(p)

    return pokemon_list


def load_moves(filename):
    moves_stats = {}
    with open(filename, newline='') as csvfile:
        reader = csv.reader(csvfile)
        header = next(reader)
        
        for row in reader:
            name = row[0]
            type = row[1]
            category = row[2]
            contest = row[3]
            pp = row[4]
            power = row[5]
            accuracy = row[6]
            moves[name] = {
                "type": mtype,
                "power": int(power) if power.isdigit() else 0,
            }

        
    return moves



def main():
    
    print("\nWelcome to Pokemon Colosseum!\n")
    print("------------------------------------")

    player_name = input("Enter Player Name: ")
    while True:
        if player_name:
            break
        print("Player name cannot be empty. Please enter a name.")
        player_name = input("Enter Player Name: ").strip()

    all_pokemon = load_pokemon("pokemon-data.csv")
    # team_player, team_rocket = build_teams(all_pokemon)

    player_team = Pokemon.pokemon_generates(all_pokemon)
    rocket_team = Pokemon.pokemon_generates(all_pokemon)
    rocket_pokedex = rocket_team[0]
    player_pokedex = player_team[0]

    print("\n------------------------------------\n")
    print(f"Team Rocket enters with {', '.join(p.name for p in rocket_team)}.")
    print(f"Team {player_name} enters with {', '.join(p.name for p in player_team)}.")
    print("\n------------------------------------\n")

    print("Let the battle begin!")

    print("\n------------------------------------\n")

    starter = Pokemon.coin_toss()
    turn = starter

    

    if starter == "Rocket":
        print("Coin toss goes to ----- Team Rocket to start the attack!\n")
    else:
        print(f"Coin toss goes to ----- Team {player_name} to start the attack!\n")
    while (player_team and rocket_team):
            
            if turn == "Rocket":
                move = Pokemon.rocket_moves(rocket_pokedex)
                if move is None:
                    print(f"Team Rocket's {rocket_pokedex.name} has no moves available.")
                else:
                    print(f"Team Rocket's {rocket_pokedex.name} cast '{move}' to {player_pokedex.name}")
                    print(f"")

                turn = "Player"
                
            elif turn == "Player":
                move = Pokemon.available_moves(player_pokedex, player_name)
                print(f"{player_pokedex.name} cast '{move}' to {rocket_pokedex.name}")
                turn = "Rocket"





if __name__ == "__main__":
    main()

