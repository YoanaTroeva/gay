"""Kingdom is a class that stores the state of the kingdom using the variables: 
day, number of healthy peasants, number of infected peasants, number of dead and undead, how much gold the king (the player) has, 
how much fear the peasants feel (they could riot if it's at maximum), and what is the plague's strength
"""
import random

class Kingdom:
    
    def __init__(self): 
        self.day = 1
        self.healthy = 100
        self.infected = 5
        self.dead = 0
        self.undead = 0
        self.gold = 300
        self.food = 160
        self.fear = 10
        self.plague_strength = 0.05
        self.threat = 0 

    def display_stats(self):
        """Returns a formatted summary of the kingdom's current state."""
        return (
            f"=== KINGDOM STATUS ===\n"
            f"Day: {self.day}\n\n"
            f"Healthy Peasants: {self.healthy}\n"
            f"Infected Peasants: {self.infected}\n"
            f"Dead Peasants: {self.dead}\n"
            f"Undead Army: {self.undead}\n\n"
            f"Gold: {self.gold}\n"
            f"Food: {self.food}\n"
            f"Fear: {self.fear}\n\n"
            f"Plague Strength: {self.plague_strength:.2f}"
            f"\nHoly Crusader Threat Level: {self.threat}\n"
        )

    def collect_daily_income(self):
        """Collects a small automatic income from trade with other kingdoms."""
        income = 35
        self.gold += income
        return f"Your kingdom collects {income} gold from trade with neighboring kingdoms."
    
    def collect_taxes(self):
        """Collects taxes from peasants and increases fear."""
        tax_income = self.healthy * 2 + self.infected * 1
        self.gold += tax_income
        self.fear += 4
        self.limit_values()
        return f"The crown collects {tax_income} gold in taxes. Fear increases by 5."
    
    def send_healers(self):
        """Uses gold and food to heal infected peasants."""
        if self.gold >= 50 and self.food >= 10:
            heal_amount = min(10, self.infected)  # Heal up to 10 infected per turn
            self.healthy += heal_amount
            self.infected -= heal_amount
            self.gold -= 50
            self.food -= 10
            self.fear -= 1
            self.limit_values()
            return f" {heal_amount} infected peasants have been healed."
        else:
            return "Not enough resources to send healers!"
    
    def raise_undead(self):
        """Raises dead peasants as undead soldiers to fight the holy crusaders attack."""
        if self.dead > 0:
            new_undead = min(5, self.dead)  # Raise up to 5 undead per turn
            self.undead += new_undead
            self.dead -= new_undead
            self.fear += 3
            self.limit_values()
            return f"{new_undead} dead peasants have been raised as undead soldiers for your army, Your Majesty."
        else: 
            return "No dead peasants to raise for your undead army!"
        
    def spread_plague(self):
        """Infects healthy peasants based on the current plague strength."""
        new_infections = int(self.healthy * self.plague_strength)
        new_infections = min(new_infections, self.healthy)
        self.healthy -= new_infections
        self.infected += new_infections
        return f"The plague spreads, infecting {new_infections} healthy peasants."

    def apply_deaths(self):
        """Some infected people die at the end of each day."""
        deaths = int(self.infected * 0.1)  # 10% of infected die each turn
        deaths = min(deaths, self.infected)  # Can't have more deaths than infected
        self.infected -= deaths
        self.dead += deaths
        return f"{deaths} infected peasants have died from the plague."

    def produce_food(self):
        """Healthy peasants produce food each turn. """
        food_produced = self.healthy // 2 # Each healthy peasant produces 2 units of food per turn
        self.food += food_produced
        return f"Your healthy peasants have produced {food_produced} units of food this day."
    

    def buy_food(self):
        """Allows the player to buy food with gold."""
        if self.gold >= 80:
            self.food += 70
            self.gold -= 80
            return "You have bought 70 units of food for 80 gold."
        else:
            return "Not enough gold to buy food!"
        

    def consume_food(self):
        """Consumes food each turn and applies starvation if food is insufficient."""
        food_consumed = self.healthy * 1 + self.infected * 2 # infected people consuming more than healthy ones
        if food_consumed > self.food:
            food_shortage = food_consumed - self.food
            self.food = 0
            self.fear += 10
            self.limit_values() 
            starvation_deaths = int(food_shortage / 5)  # Each 5 units of food shortage causes 1 death
            starvation_deaths = min(starvation_deaths, self.healthy)  # Can't have more deaths than population

            self.healthy -= starvation_deaths
            self.dead += starvation_deaths
            return f"Famine strikes your kingdom, Your Majesty! {starvation_deaths} peasants have starved to death."

        else:
            self.food -= food_consumed
            return f"Your kingdom consumed {food_consumed} units of food this day."
        
    def new_fear(self):
        """Increase fear based on the number of dead and undead."""
        self.fear += (self.dead//20) + (self.undead//30)
        self.limit_values()

    def increase_threat(self):
        """Increases the threat of a holy crusader attack every 5 days"""
        threat_increase = random.randint(1, 5)  # Randomly increase threat by 1 to 5 each turn
        self.threat += threat_increase
        return f"The threat of a holy crusader attack increases! Current threat level: {self.threat}"

    def holy_crusader_threat(self):
        """Every 5 day, enemies attack and undead soldiers have to defend the kingdom."""
        if self.day % 5 != 0:
            return ""
        if self.undead >= self.threat:
            self.undead -= self.threat 
            message = f"A crusader attack occurs! Your undead army defends the kingdom, but you lose {self.threat} undead soldiers in the battle."
        else:
            missing_soldiers = self.threat - self.undead
            self.undead = 0

            peasant_deaths = min(missing_soldiers, self.healthy)
            self.healthy -= peasant_deaths
            self.dead += peasant_deaths
            self.fear += 10
            self.limit_values()

            message = f"A crusader attack occurs! The undead soldiers couldn't protect your kingdom, and {peasant_deaths} peasants have died in the battle. Your undead army is completely wiped out."

        self.threat = 0 # reset threat 
        self.limit_values()
        return message

    def pay_ransom(self):
        """Pays a ransom to the holy crusaders to avoid an attack, but increases fear."""
        bribe_amount = self.threat * 4 
        if self.gold >= bribe_amount:
            self.gold -= bribe_amount
            self.threat = 0
            self.fear += 2
            self.limit_values()
            
            return f"You pay a ransom of {bribe_amount} gold to the holy crusaders to avoid the attack."
        
        message = "Not enough gold to pay the ransom!"
        message += self.fight_crusaders()  # If the player can't pay, they have to fight
        return message
               
    def fight_crusaders(self):
        """Fights the holy crusaders with the undead army."""
        if self.undead >= self.threat:
            self.undead -= self.threat 
            message = f"Your undead army defeats the holy crusaders, but you lose {self.threat} undead soldiers"
        else:
            missing_soldiers = self.threat - self.undead
            self.undead = 0 
            peasant_deaths = min(missing_soldiers, self.healthy)
            self.healthy -= peasant_deaths
            self.dead += peasant_deaths
            self.fear += 10
            self.limit_values()
            message = f"Your undead army fights the holy crusaders, but they are overwhelmed. {peasant_deaths} peasants have died in the battle, and your undead army is completely wiped out."
        
        self.threat = 0 # reset threat
        return message
    




    def end_turn(self):
        """Applies all automatic changes at the end of one day"""
        self.new_fear()

        # Increase plague strength over time
        self.plague_strength += 0.01


    
        self.limit_values()
        # Advance to the next day
        self.day += 1
        
        return("The day ends.. "
               + self.spread_plague()
               + self.collect_daily_income()
               + self.apply_deaths()
               + self.produce_food()
               + self.consume_food()
               +self.increase_threat()
        )
        
        
    
    def limit_values(self):
        """Game ends if fear reaches 100, or if plague strength reaches 1.0"""
        self.fear = max(0, min(self.fear, 100))
        self.plague_strength = max(0.0, min(self.plague_strength, 1.0))