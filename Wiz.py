class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health  

    def attack(self, opponent):
        damage = self.attack_power
        
        opponent.health -= self.attack_power
        print(f"{self.name} attacks {opponent.name} for {self.attack_power} damage!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")

    def display_stats(self):
        print(f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}")

    def heal(self):
        heal_amount = 20
        self.health += heal_amount
        if self.health > self.max_health:
            self.health = self.max_health
        print(f"{self.name} heals for {heal_amount}! Current health: {self.health}/{self.max_health}")
        
# Warrior class (inherits from Character)
class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25)
    def special_ability(self, opponent):
        damage = self.attack_power * 2
        print('\nAbility:')
        print('1. Sucker Punch (Double Damage)')
        print('2. Death Blow (Instant Kill)')
        action = input("\nChoose your special ability: ")
        
        if action == '1':
            opponent.health -= damage
            print(f"{self.name} uses Sucker Punch on {opponent.name} for {damage} damage!")
        elif action == '2':
            opponent.health = 0
            print(f"{self.name} uses Death Blow on {opponent.name}! It's an instant kill!")
            if opponent.health <= 0:
                print(f"{opponent.name} has been defeated!")
        
# Mage class (inherits from Character)
class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)
    def special_ability(self, opponent):
        damage = self.attack_power * 2
        print('\nAbility:')
        print('1. Fireball (Double Damage)')
        print('2. Ice Blast (Freeze Opponent)')
        action = input("\nChoose your special ability: ")
        
        
        if action == '1':
            opponent.health -= damage
            print(f"{self.name} casts Fireball on {opponent.name} for {damage} damage!")
        elif action == '2':
            opponent.health -= self.attack_power
            print(f"{self.name} casts Ice Blast on {opponent.name}, dealing {self.attack_power} damage and freezing them!")
            print(f"{opponent.name} is frozen and misses their next turn!")
            if opponent.health <= 0:    
                print(f"{opponent.name} has been defeated!")
   
# EvilWizard class (inherits from Character)
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15)

    def regenerate(self):
        self.health += 5
        print(f"{self.name} regenerates 5 health! Current health: {self.health}")
        
class Spike(Character):
    def __init__(self, name):
        super().__init__(name, health=120, attack_power=45)
    def special_ability(self, opponent):
        damage = self.attack_power * 2
        print('\nAbility:')
        print('1. Poison Stab (Double Damage)')
        print('2. Venomous Bite (Poison Opponent)')
        action = input("\nChoose your special ability: ")
        
        if action == '1':
            opponent.health -= damage
            print(f"{self.name} uses Poison Stab on {opponent.name} for {damage} damage!")
        elif action == '2':
            opponent.health -= self.attack_power
            print(f"{self.name} uses Venomous Bite on {opponent.name}, dealing {self.attack_power} damage and poisoning them!")
            print(f"{opponent.name} is poisoned and will take additional damage over time!")
            if self.health > self.max_health:
                self.health = self.max_health
                print(f"\n{self.name} attacks {opponent.name} and does {damage} health is fully restored to {self.max_health}!")
                print(f"\n{self.name}'s health is fully restored to {self.max_health}!")
   
        
class Rambo(Character):
    def __init__(self, name):
        super().__init__(name, health=200, attack_power=40) 
    def special_ability(self, opponent):
        damage = self.attack_power * 2
        print('\nAbility:')
        print('1. Rapid Fire (Double Damage)')
        print('2. Grenade Throw (Area Damage)')
        action = input("\nChoose your special ability: ")
        
        if action == '1':
            damage = self.attack_power * 4
            opponent.health -= damage
            print(f"{self.name} uses Rapid Fire on {opponent.name} for {damage} damage!")
        elif action == '2':
            opponent.health -= self.attack_power
            print(f"{self.name} throws a Grenade at {opponent.name}, dealing {self.attack_power} area damage!")
            if opponent.health <= 0:
                print(f"{opponent.name} has been defeated!")
    
def create_character():
    print("Choose your character class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Spike") 
    print("4. Rambo")  

    class_choice = input("\n Enter the number of your class choice: ")
    name = input("Enter your character's name: ")

    if class_choice == '1':
        return Warrior(name)
    elif class_choice == '2':
        return Mage(name)
    elif class_choice == '3':
        return Spike(name)
    elif class_choice == '4':
        return Rambo(name)
    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Warrior(name)

def battle(player, wizard):
    while wizard.health > 0 and player.health > 0:
        print("\n--- Your Turn ---")
        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        print("4. View Stats")

        choice = input("\n Choose an action: ")

        if choice == '1':
            player.attack(wizard)
        elif choice == '2':
            player.special_ability(wizard)
        elif choice == '3':
            player.heal()
        elif choice == '4':
            player.display_stats()
        else:
            print("Invalid choice. Try again.")

        if wizard.health > 0:
            wizard.regenerate()
            wizard.attack(player)

        if player.health <= 0:
            print(f"{player.name} has been defeated!")
            break

    if wizard.health <= 0:
        print(f"The wizard {wizard.name} has been defeated by {player.name}!")

def main():
    player = create_character()
    wizard = EvilWizard("The Dark Wizard")
    battle(player, wizard)

if __name__ == "__main__":
    main()


