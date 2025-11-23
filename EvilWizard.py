# Base Character class
class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health  

    def attack(self, opponent):
        import random
        damage = random.randint(self.attack_power - 5, self.attack_power + 5)
        opponent.health -= damage
        print(f"{self.name} attacks {opponent.name} for {damage} damage!")
        if opponent.health <= 0:
            opponent.health = 0
            print(f"{opponent.name} has been defeated!")

    def heal(self):
        heal_amount = 20
        self.health += heal_amount
        if self.health > self.max_health:
            self.health = self.max_health
        print(f"{self.name} heals for {heal_amount}! Current health: {self.health}")

    def display_stats(self):
        print(f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}")

# Warrior class (inherits from Character)
class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25)
    
    def power_strike(self, opponent):
        import random
        strike_damage = self.attack_power + random.randint(8, 15)
        opponent.health -= strike_damage
        print(f"{self.name} performs Power Strike on {opponent.name} for {strike_damage} damage!")
        if opponent.health <= 0:
            opponent.health = 0
            print(f"{opponent.name} has been defeated!")

    def shield_block(self):
        self.shield_blocking = True
        print(f"{self.name} raises a shield to block the next attack!")

    def regenerate(self):
        self.health += 10
        if self.health > self.max_health:
            self.health = self.max_health
        print(f"{self.name} regenerates 10 health! Current health: {self.health}")
        self.shield_blocking = False
    
    def display_stats(self):
        super().display_stats()
        print("Class: Warrior")

# Mage class (inherits from Character)
class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)
    
    def cast_spell(self, opponent):
        import random
        spell_damage = self.attack_power + random.randint(12, 20)
        opponent.health -= spell_damage
        print(f"{self.name} casts Fireball on {opponent.name} for {spell_damage} damage!")
        if opponent.health <= 0:
            opponent.health = 0
            print(f"{opponent.name} has been defeated!")

    def magic_barrier(self):
        self.barrier_active = True
        print(f"{self.name} conjures a Magic Barrier to block the next attack!")

    def regenerate(self):
        self.health += 5
        if self.health > self.max_health:
            self.health = self.max_health
        print(f"{self.name} regenerates 5 health! Current health: {self.health}")
        self.barrier_active = False
    
    def display_stats(self):
        super().display_stats()
        print("Class: Mage")
        
# Archer class (inherits from Character)
class Archer(Character):
    def __init__(self, name):
        super().__init__(name, health=120, attack_power=20)
    
    def quick_shot(self, opponent):
        import random
        damage1 = random.randint(self.attack_power - 3, self.attack_power + 3)
        damage2 = random.randint(self.attack_power - 3, self.attack_power + 3)
        total_damage = damage1 + damage2
        opponent.health -= total_damage
        print(f"{self.name} uses Quick Shot! Two arrows hit {opponent.name} for {total_damage} damage!")
        if opponent.health <= 0:
            opponent.health = 0
            print(f"{opponent.name} has been defeated!")

    def evade(self):
        self.evading = True
        print(f"{self.name} prepares to evade the next attack!")

    def poison_arrow(self, opponent):
        import random
        damage = self.attack_power + random.randint(5, 12)
        opponent.health -= damage
        print(f"{self.name} shoots a Poison Arrow at {opponent.name} for {damage} damage! {opponent.name} will take extra damage next turn.")
        opponent.poisoned = True
    
    def regenerate(self):
        self.health += 7
        if self.health > self.max_health:
            self.health = self.max_health
        print(f"{self.name} regenerates 7 health! Current health: {self.health}")
        self.evading = False
        self.poisoned = False
    
    def display_stats(self):
        super().display_stats()
        print("Class: Archer")

# Paladin class (inherits from Character)
class Paladin(Character):
    def __init__(self, name):
        super().__init__(name, health=160, attack_power=30)
    
    def holy_strike(self, opponent):
        import random
        bonus = random.randint(15, 25)
        holy_damage = self.attack_power + bonus
        opponent.health -= holy_damage
        print(f"{self.name} performs Holy Strike on {opponent.name} for {holy_damage} damage!")
        if opponent.health <= 0:
            opponent.health = 0
            print(f"{opponent.name} has been defeated!")

    def divine_shield(self):
        self.shielded = True
        print(f"{self.name} is protected by Divine Shield and will block the next attack!")

    def lay_on_hands(self):
        heal_amount = 35
        self.health += heal_amount
        if self.health > self.max_health:
            self.health = self.max_health
        print(f"{self.name} uses Lay on Hands and heals for {heal_amount}! Current health: {self.health}")
    
    def display_stats(self):
        super().display_stats()
        print("Class: Paladin")
    
    def regenerate(self):
        self.health += 8
        if self.health > self.max_health:
            self.health = self.max_health
        print(f"{self.name} regenerates 8 health! Current health: {self.health}")
        self.shielded = False
    
    def display_stats(self):
        super().display_stats()
        print("Class: Paladin")

# EvilWizard class (inherits from Character)
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15)
    
    def attack(self, opponent):
        # Check for evade, shield, barrier, or block
        if hasattr(opponent, 'evading') and opponent.evading:
            print(f"{opponent.name} evades the attack!")
            opponent.evading = False
            return
        if hasattr(opponent, 'shielded') and opponent.shielded:
            print(f"{opponent.name}'s Divine Shield blocks the attack!")
            opponent.shielded = False
            return
        if hasattr(opponent, 'barrier_active') and opponent.barrier_active:
            print(f"{opponent.name}'s Magic Barrier absorbs the attack!")
            opponent.barrier_active = False
            return
        if hasattr(opponent, 'shield_blocking') and opponent.shield_blocking:
            print(f"{opponent.name}'s Shield Block blocks the attack!")
            opponent.shield_blocking = False
            return
        super().attack(opponent)
        print(f"{self.name} casts a dark spell after attacking!")
        # Poison effect
        if hasattr(opponent, 'poisoned') and opponent.poisoned:
            print(f"{opponent.name} suffers poison damage!")
            opponent.health -= 10
            if opponent.health <= 0:
                opponent.health = 0
                print(f"{opponent.name} has been defeated!")

    def regenerate(self):
        self.health += 5
        print(f"{self.name} regenerates 5 health! Current health: {self.health}")
        
    def display_stats(self):
        super().display_stats()
        print("Class: Evil Wizard")


def create_character():
    print("Choose your character class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Archer") 
    print("4. Paladin") 
    print("5. Evil Wizard")
    print("-----------------------") 

    class_choice = input("Enter the number of your class choice: ")
    name = input("Enter your character's name: ")

    if class_choice == '1':
        return Warrior(name)
    elif class_choice == '2':
        return Mage(name)
    elif class_choice == '3':
        return Archer(name)
    elif class_choice == '4':
        return Paladin(name)
    elif class_choice == '5':
        return EvilWizard(name)
    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Warrior(name)

def battle(player, wizard):
    # Initialize status flags for all classes
    if isinstance(player, Archer):
        player.evading = False
        player.poisoned = False
    if isinstance(player, Paladin):
        player.shielded = False
    if isinstance(player, Warrior):
        player.shield_blocking = False
    if isinstance(player, Mage):
        player.barrier_active = False

    while wizard.health > 0 and player.health > 0:
        print("\n--- Your Turn ---")
        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        print("4. View Stats")

        choice = input("Choose an action: ")

        if choice == '1':
            player.attack(wizard)
        elif choice == '2':
            # Warrior
            if isinstance(player, Warrior):
                print("1. Power Strike\n2. Shield Block")
                sub = input("Choose ability: ")
                if sub == '1':
                    player.power_strike(wizard)
                elif sub == '2':
                    player.shield_blocking = True
                    player.shield_block()
            # Mage
            elif isinstance(player, Mage):
                print("1. Cast Spell\n2. Magic Barrier")
                sub = input("Choose ability: ")
                if sub == '1':
                    player.cast_spell(wizard)
                elif sub == '2':
                    player.barrier_active = True
                    player.magic_barrier()
            # Archer
            elif isinstance(player, Archer):
                print("1. Quick Shot\n2. Poison Arrow\n3. Evade")
                sub = input("Choose ability: ")
                if sub == '1':
                    player.quick_shot(wizard)
                elif sub == '2':
                    player.poison_arrow(wizard)
                elif sub == '3':
                    player.evading = True
                    player.evade()
            # Paladin
            elif isinstance(player, Paladin):
                print("1. Holy Strike\n2. Divine Shield\n3. Lay on Hands")
                sub = input("Choose ability: ")
                if sub == '1':
                    player.holy_strike(wizard)
                elif sub == '2':
                    player.shielded = True
                    player.divine_shield()
                elif sub == '3':
                    player.lay_on_hands()
        elif choice == '3':
            player.heal()
        elif choice == '4':
            player.display_stats()
            wizard.display_stats()
        else:
            print("Invalid choice. Try again.")

        # Check for wizard defeat
        if wizard.health <= 0:
            print(f"The wizard {wizard.name} has been defeated by {player.name}!")
            print("Congratulations! You have defeated the Evil Wizard!")
            break

        # Wizard's turn
        print("\n--- Evil Wizard's Turn ---")
        wizard.regenerate()
        wizard.attack(player)

        # Check for player defeat
        if player.health <= 0:
            print(f"{player.name} has been defeated! The Evil Wizard wins!")
            print("Game Over. Evil prevails!")
            break

def main():
    player = create_character()
    wizard = EvilWizard("The Dark Wizard")
    battle(player, wizard)

if __name__ == "__main__":
    main()
