import math
import random

class Calculation:
    MATCHUP_TABLE = {
        "Normal": {"Normal": 1, "Fire": 1, "Water": 1, "Electric": 1, "Grass": 1},
        "Fire": {"Normal": 1, "Fire": 0.5, "Water": 0.5, "Electric": 1, "Grass": 2},
        "Water": {"Normal": 1, "Fire": 2, "Water": 0.5, "Electric": 1, "Grass": 0.5},
        "Electric": {"Normal": 1, "Fire": 1, "Water": 2, "Electric": 0.5, "Grass": 0.5},
        "Grass": {"Normal": 1, "Fire": 0.5, "Water": 2, "Electric": 1, "Grass": 0.5},
    }

    def type_effectiveness(move_type, defender_type):
        return MATCHUP_TABLE.get(move_type, {}).get(defender_type, 1)

    def damage(power, attacker, defender, move_type):
        stab = 1.5 if move_type == attacker.type else 1
        te = type_effectiveness(move_type, defender.type)
        rand = random.uniform(0.5, 1.0)
        dmg = power * attacker.attack / defender.defense * stab * te * rand
        return math.ceil(dmg)


    def damage_calc(power, attacker, defender, move_type):
    
        stab = 1
        if(attacker.type == defender.type):
            stab = 1.5
        
        type_efficiency = type_effectiveness(move_type, defender.type) 
        rand = random.uniform(0.5, 1)
        dmg = power * (attacker.attack / defender.defense) * stab * type_efficiency * rand
        return dmg