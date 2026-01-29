from math import*
import time
import sys
import random

ai = True
characters = {}

def delay_print(s):
    for c in s:
        sys.stdout.write(c)
        sys.stdout.flush()
        time.sleep(0.05)

def create_character():
    name = input("Enter your character's name: ")
    points = 10
    stats = {'MAGIC':0, 'STR':0, 'SPD':0}
    while points > 0:
        print(f'Attribute Points Available: {points}')
        time.sleep(0.2)
        print("Current Stats: ")
        time.sleep(0.2)
        for key in stats:
            print(f'{key}: {stats[key]}')
            time.sleep(0.2)
        print("Choose your stats: ")
        time.sleep(0.2)
        for key in stats:
            num = int(input(f'{key}: '))
            time.sleep(0.2)
            points -= num
            while True:
                if points < 0:
                    points += num
                    print("You don't have enough points for that.")
                    time.sleep(0.2)
                    num = int(input(f'{key}: '))
                    time.sleep(0.2)
                    points -= num
                else:
                    break
            stats[key] += num
    print("Current Stats: ")
    time.sleep(0.2)
    for key in stats:
        print(f'{key}: {stats[key]}')
        time.sleep(0.2)
    Player_1  = Wizard(name, ['Stupefy', 'Diffindo', 'Flipendo', 'Expelliarmus'], stats)
    return Player_1


def spell_effect(spell, name):
    if spell == 'Stupefy':
        delay_print(f"A red flash emitted from {name}'s wand!\n\n")
    elif spell == 'Diffindo':
        delay_print('A white slash flew through the air!\n\n')
    elif spell == 'Flipendo':
        delay_print(f"A purple flash emitted from {name}'s wand!\n\n")
    elif spell == 'Expelliarmus':
        delay_print(f"A scarlet flash emitted from {name}'s wand!\n\n")

class Wizard:
    def __init__(self, name, spells, attributes, health='===================='):
        self.name = name
        self.spells = spells
        self.attributes = attributes
        self.magic = attributes['MAGIC']
        self.strength = attributes['STR']
        self.speed = attributes['SPD']
        self.bars = 20
        self.health = health
        characters[self.name] = self.attributes

    def damage(self, enemy, damage_counter, spell):
        if spell == 'Stupefy':
            delay_print(f"{self.name} has been stunned!\n")
            self.bars -= int((random.randint(1, 12) - self.attributes['STR'])+ enemy.attributes["MAGIC"]+5)
            self.health = ''
            self.health += "="*self.bars
            self.attributes["MAGIC"] -= self.magic//2
            self.attributes["STR"] -= self.strength//2
            self.attributes["SPD"] -= self.speed//2
            '''self.magic -= self.magic//2
            self.strength -= self.strength//2
            self.speed -= self.speed//2'''
        elif spell == 'Diffindo':
            delay_print(f"{self.name} has been slashed in the chest!\n")
            self.bars -= (random.randint(1, 10) - self.attributes['STR'] + enemy.attributes["MAGIC"]+3)
            self.health = ''
            self.health += "="*self.bars
            self.attributes["STR"] -= self.strength
            self.attributes["SPD"] -= self.speed//2
        elif spell == 'Flipendo':
            delay_print(f"{self.name} has been knocked back onto the floor!\n")
            self.bars -= (random.randint(1, 6) - self.attributes['STR'] + enemy.attributes["MAGIC"]+2)
            self.health = ''
            self.health += "="*self.bars
            self.attributes["STR"] -= self.strength//2
            self.attributes["SPD"] -= (self.speed//2) + 1
        elif spell == 'Expelliarmus':
            delay_print(f"{self.name}'s wand flew through the air!\n")
            self.bars -= (random.randint(1, 6) - self.attributes['STR'] + enemy.attributes["MAGIC"])
            self.health = ''
            self.health += "="*self.bars
            self.attributes["MAGIC"] -= 100

    def counter(self, enemy, ai):
        wizard2_magic_check = random.randint(1, 20) + enemy.attributes["MAGIC"]
        counters = ('Cast Protego', 'Dodge', 'Do Nothing')
        index = 0
        if ai:
            if (self.attributes["MAGIC"] > self.attributes["SPD"]):
                index = 1
            elif (self.attributes["SPD"] > self.attributes["MAGIC"]):
                index = 2
            else:
                index = random.randint(1, 2)
        else:
            delay_print(f'{self.name}, would you like to cast a Shield Charm or dodge the incoming spell?\n')
            for i, x in enumerate(counters):
                print(f'{i+1}.', x)
            index = int(input("Choose one: "))
        if index == 1:
            magic_check = random.randint(1, 20) + self.attributes["MAGIC"]
            damage_counter = abs(magic_check - wizard2_magic_check)
            if magic_check >= wizard2_magic_check:
                delay_print("Protego!\n")
                time.sleep(0.5)
                delay_print(f"{self.name}'s Shield Charm was successful...\n")
                if magic_check > 20:
                    delay_print(f"The spell ricocheted back towards {enemy.name}!\n")
                    return True, True, damage_counter
                else:
                    delay_print(f"{enemy.name}'s spell bounced harmlessly off {self.name}'s Shield Charm!\n")
                return True, False, damage_counter
            else:
                delay_print("Protego!\n")
                time.sleep(0.5)
                delay_print(f"{enemy.name}'s spell broke through {self.name}'s Shield Charm!\n")
                return False, False, damage_counter
        elif index == 2:
            speed_check = random.randint(1, 20) + self.attributes["SPD"]
            damage_counter = abs(speed_check - wizard2_magic_check)
            if speed_check >= wizard2_magic_check:
                delay_print(f"{self.name} dodged {enemy.name}'s spell!\n")
                return True, False, damage_counter
            else:
                delay_print(f"{self.name} wasn't quick enough to dodge {enemy.name}'s spell!\n")
                return False, False, damage_counter
        elif index == 3:
            strength_check = random.randint(1, 20) + self.attributes["STR"]
            damage_counter = abs(strength_check - wizard2_magic_check)
            return False, False, damage_counter
        
    def counter_no_wand(self, enemy, ai):
        wizard2_magic_check = random.randint(1, 20) + enemy.attributes["MAGIC"]
        counters = ('Dodge', 'Do Nothing')
        index = 0
        if ai:
            index = 1
        else:
            delay_print(f'{self.name}, would you like to dodge the incoming spell?\n')
            for i, x in enumerate(counters):
                print(f'{i+1}.', x)
            index = int(input("Choose one: "))
        if index == 1:
            speed_check = random.randint(1, 20) + self.attributes["SPD"]
            damage_counter = abs(speed_check - wizard2_magic_check)
            if speed_check >= wizard2_magic_check:
                delay_print(f"{self.name} dodged {enemy.name}'s spell!\n")
                return True, False, damage_counter
            else:
                delay_print(f"{self.name} wasn't quick enough to dodge {enemy.name}'s spell!\n")
                return False, False, damage_counter
        elif index == 2:
            strength_check = random.randint(1, 20) + self.attributes["STR"]
            damage_counter = abs(strength_check - wizard2_magic_check)
            return False, False, damage_counter

            

    
    def duel(self, Wizard2, ai):
        ticker = 0
        while(self.bars > 0) and (Wizard2.bars > 0):
            print(f'\n{self.name}\nHLTH\t{self.health}\n')
            time.sleep(0.05)

            print(f'{Wizard2.name}\nHLTH\t{Wizard2.health}\n')
            time.sleep(0.05)
            counter_ai = False
            delay_print(f"{self.name}'s spells:\n")
            if self.attributes["MAGIC"] < -50:
                delay_print(f"{self.name} doesn't have a wand!\n")
                time.sleep(0.5)
            else:
                for i, x in enumerate(self.spells):
                    print(f'{i+1}.', x)
                index = int(input("Choose a spell: "))
                self_spell = self.spells[index - 1]
            if ai:
                counter_ai = True
                if Wizard2.attributes["MAGIC"] < -50:
                    delay_print(f"{Wizard2.name} doesn't have a wand!\n")
                    time.sleep(0.5)
                else:
                    Wizard2_spell = Wizard2.spells[random.randint(1, len(Wizard2.spells)) - 1]
            else:
                if Wizard2.attributes["MAGIC"] < -50:
                    delay_print(f"{Wizard2.name} doesn't have a wand!\n")
                    time.sleep(0.5)
                else:
                    delay_print(f"{Wizard2.name}'s spells:\n")
                    for i, x in enumerate(Wizard2.spells):
                        print(f'{i+1}.', x)
                    index = int(input("Choose a spell: "))
                    Wizard2_spell = self.spells[index - 1]
            if self.attributes["MAGIC"] < -50:
                speed_check1 = 0
            else:
                speed_check1 = random.randint(1, 20) + self.attributes["SPD"]
            if Wizard2.attributes["MAGIC"] < -50:
                speed_check2 = 0
            else:
                speed_check2 = random.randint(1, 20) + Wizard2.attributes["SPD"]

            while speed_check1 == speed_check2:
                speed_check1 = random.randint(1, 20) + self.attributes["SPD"]
                speed_check2 = random.randint(1, 20) + Wizard2.attributes["SPD"]
            
            if speed_check1 > speed_check2:
                delay_print(f'{self_spell}!\n{self.name} cast {self_spell}\n')
                spell_effect(self_spell, self.name)
                if Wizard2.attributes["MAGIC"] < -50:
                    Wizard2_counter = Wizard2.counter_no_wand(self, counter_ai)
                else:
                    Wizard2_counter = Wizard2.counter(self, counter_ai)
                if Wizard2_counter[0] == False:
                    Wizard2.damage(self, Wizard2_counter[2], self_spell)
                    #ticker2 += 1
                elif (Wizard2_counter[0] == True) and (Wizard2_counter[1] == True):
                    self.damage(Wizard2, Wizard2_counter[2], self_spell)
                    #ticker1 += 1
                time.sleep(1)
            elif speed_check2 > speed_check1:
                delay_print(f'{Wizard2_spell}!\n{Wizard2.name} cast {Wizard2_spell}\n')
                spell_effect(Wizard2_spell, Wizard2.name)
                if self.attributes["MAGIC"] < -50:
                    self_counter = self.counter_no_wand(Wizard2, False)
                else:
                    self_counter = self.counter(Wizard2, False)
                if self_counter[0] == False:
                    self.damage(Wizard2, self_counter[2], Wizard2_spell)
                    #ticker1 += 1
                elif (self_counter[0] == True) and (self_counter[1] == True):
                    Wizard2.damage(self, self_counter[2], Wizard2_spell)
                    #ticker2 += 1
                time.sleep(1)
            

            if (self.attributes["MAGIC"] < -50) or (Wizard2.attributes["MAGIC"] < -50):
                ticker += 1
            if ticker == 2:
                if self.attributes["MAGIC"] < -50:
                    self.attributes["MAGIC"] -= self.attributes["MAGIC"]
                    self.attributes["MAGIC"] += self.speed

                if Wizard2.attributes["MAGIC"] < -50:
                    Wizard2.attributes["MAGIC"] -= Wizard2.attributes["MAGIC"]
                    Wizard2.attributes["MAGIC"] += Wizard2.speed
                ticker -= 2
            if self.bars <= 0:
                delay_print(f"{Wizard2.name} has won the duel!")
                break
            if Wizard2.bars <= 0:
                delay_print(f"{self.name} has won the duel!")
                break

             

def main():
    Player_1 = create_character()
    #Player_2 = create_character()
    Harry_Potter  = Wizard('Harry Potter', ['Stupefy', 'Diffindo', 'Flipendo', 'Expelliarmus'], {'MAGIC' : 4, 'STR' : 3, 'SPD' : 3})
    Draco_Malfoy  = Wizard("Draco Malfoy", ['Stupefy', 'Diffindo', 'Flipendo', 'Expelliarmus'], {'MAGIC' : 4, 'STR' : 2, 'SPD' : 4})
    Voldemort = Wizard("Voldemort", ['Stupefy', 'Diffindo', 'Flipendo', 'Expelliarmus'], {'MAGIC' : 9, 'STR' : 5, 'SPD' : 7})
    Player_1.duel(Harry_Potter, True)


if __name__ == '__main__':
    try:
        main()
    except:
        print("\nError")