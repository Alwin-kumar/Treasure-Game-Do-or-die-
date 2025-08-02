print(r'''


                    ____...------------...____
               _.-"` /o/__ ____ __ __  __ \o\_`"-._
             .'     / /                    \ \     '.
             |=====/o/======================\o\=====|
             |____/_/________..____..________\_\____|
             /   _/ \_     <_o#\__/#o_>     _/ \_   \
             \_________\####/_________/
              |===\!/========================\!/===|
              |   |=|          .---.         |=|   |
              |===|o|=========/     \========|o|===|
              |   | |         \() ()/        | |   |
              |===|o|======{'-.) A (.-'}=====|o|===|
              | __/ \__     '-.\uuu/.-'    __/ \__ |
              |==== .'.'^'.'.====|
              |  _\o/   __  {.' __  '.} _   _\o/  _|
              `""""-""""""""""""""""""""""""""-""""`





''')

dir = input ("Where you Want to go ? L or R : ")
if dir == "L":
    print("You Went to a Mysterious Lake! Something Fishy")
    path = input("Type 'wait' if u like to wait or 'swim ' to the shore" )
    if path == "wait":
        print("A boat Has arrived to take you and given a special Chest")
        power = input("What power you need 'Invisible' or 'raw Strength'")
        if power == "Invisible":
            print("Wow you came to lost island without any trouble")
            print("Yay you got a Chest!")
            key = input("Key 1 0r Key 2 or Key 3 or Key 4? 1\n 2\n 3\n 4\n : ")
            if key == 3:
                print ("Congratulations You Have Found The Treasure!!! Hurray...")
            else:
                print("Sorry incorrect Key! It seems You have triggered the Greater Beast Of lost island... ")
                print("You Can try to escape but you will die soon ! hahahaha.. Game over...")
        else:
            print("Sorry the Demon Beasts Over Powered You! Game Over...")
    else:
        print("you have been killed by Beasts in water! Sorry Game Over...")
else:
    print("You went to dessert! Sorry no treasure (GAME OVER...)")

