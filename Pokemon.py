import random


class Pokemon:
    
    def __init__(poke, name, ptype, hp, attack, defense, moves):
        poke.name = name
        poke.type = ptype
        poke.max_hp = int(hp)
        poke.current_hp = int(hp)
        poke.attack = int(attack)
        poke.defense = int(defense)
        poke.moves = moves
        poke.used_move_amt = set()

    # check if the pokemon is alive
    def is_fainted(poke):
        return poke.current_hp <= 0


    # calculate when pokemon take dmg
    def take_damage(poke, dmg):
        poke.current_hp -= int(dmg)
        if poke.current_hp < 0:
            poke.current_hp = 0

    # reset the moves
    def moves_reset(poke):
        if len(poke.used_move_amt) == len(poke.moves):
            poke.used_move_amt.clear()

    # check if the moves is available
    def is_move_available(poke, idx):
        return idx not in poke.used_move_amt

    # mark when the moves have been used
    def mark_move_used(poke, idx):
        poke.used_move_amt.add(idx)

    
    def coin_toss():
        return random.choice(["Player", "Rocket"])

  
    def rocket_moves(pokemon):
        pokemon.moves_reset()
        available = [i for i in range(len(pokemon.moves)) if pokemon.is_move_available(i)]
        if not available:
            return None
        choice = random.choice(available)
        pokemon.mark_move_used(choice)
        return pokemon.moves[choice]

    def available_moves(pokemon, player):
        pokemon.moves_reset()
        while True:
            print(f"Choose the move for {pokemon.name}:")
            for i, move in enumerate(pokemon.moves, start=1):
                used = " (used)" if not pokemon.is_move_available(i - 1) else ""
                print(f"{i}. {move}{used}")

            choice = input(f"Team {player}'s choice : ").strip()
            if not choice.isdigit():
                print("Please enter a number.")
                continue

            idx = int(choice) - 1
            if idx < 0 or idx >= len(pokemon.moves):
                print("Invalid choice. Try again.")
                continue

            if not pokemon.is_move_available(idx):
                print("That move is already used. Choose another.")
                continue

            pokemon.mark_move_used(idx)
            return pokemon.moves[idx]
        
    def pokemon_generates(pokemon_list):
        return random.sample(pokemon_list, 3)

    
