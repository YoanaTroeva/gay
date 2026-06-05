from kingdom import Kingdom

kingdom = Kingdom()


while True:
    print()
    print(kingdom.display_stats())

    print("\nWhat would you like to do, Your Majesty?")
    print("1. Send healers")
    print("2. Create army from the dead")        
    print("3. Collect taxes")
    print("4. Buy food")
    print("5. End Day")
    print("6. Quit Game")

    choice = input("Enter your choice: ")
    if choice == '1':
        print(kingdom.send_healers())
    elif choice == '2':
        print(kingdom.raise_undead())
    elif choice == '3':
        print(kingdom.collect_taxes())
    elif choice == '4':
        print(kingdom.buy_food())
    elif choice == '5':
        print(kingdom.end_turn())

        if (kingdom.day - 1) % 5 == 0:
            print("\n The holy crusaders approach the kingdom's gates!")
            print(f"Threat level: {kingdom.threat}")
            print("Choose your response:")
            print("1. Pay gold")
            print("2. Fight with undead army")
            print("3. Attempt to negotiate")
           
            attack_choice = input("Enter your choice: ")
            if attack_choice == '1':
                print(kingdom.pay_ransom())
            elif attack_choice == '2':
                print(kingdom.fight_crusaders())
            elif attack_choice == '3':
                print("The crusaders laugh at your attempt to negotiate. The threat level increases by 5 and you have to choose another option.")
                kingdom.threat += 5

                print("\nChoose your response:")
                print("1. Pay gold")
                print("2. Fight with undead army")

                attack_choice = input("Enter your choice: ")

                if attack_choice == '1':
                    print(kingdom.pay_ransom())
                elif attack_choice == '2':
                    print(kingdom.fight_crusaders())
                else:
                    print("You hesitated. The crusaders took advantage and started attacking your kingdom.")
                    print(kingdom.fight_crusaders())
            else:
                print("You hesitated. The crusaders took advantage and started attacking your kingdom.")
                print(kingdom.fight_crusaders())


    elif choice == '6':
        print("You have chosen to end your reign. Farewell, Your Majesty.")
        break
    else:
        print("Invalid choice. Choose a number from 1 to 6.")

    if kingdom.fear >= 75:
        print("The peasants have revolted due to fear and oppression. Your reign has ended. Game Over.")
        break
    elif kingdom.plague_strength >= 1.0:
        print("\nThe plague has reached its maximum strength, and your kingdom is dead. Game Over.")
        break
    elif (kingdom.healthy + kingdom.infected) <= 0:
        print("\nAll your peasants have either died or turned into undead. Your kingdom is non-existent. Game Over.")
        break
    elif kingdom.day > 30:
        print("\nCongratulations, Your Majesty! You've survived the plague for 30 days and maintained your kingdom. You win!")
        break

