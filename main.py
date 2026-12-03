########################################################
# Task: Escape the Dungeon (Word Game)
# Author: -->Donavon Bell<--
# Date: -->11/27/2026<--
# Last update 12/2/2026
# Version V0.1
# Filename: main.py
# Folder: Final_Project_Donavon_Bell
########################################################

from dwg import get_difficulty, choose_beasts


def main():
    while True:
        difficulty = get_difficulty()
        choose_beasts(difficulty)

        again = input("Play again? (y/n): ").strip().lower()
        if again not in ("y", "yes"):
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()


    # Things to do.
    #rng events system -easy
    #rng damage system -easy
    #more beasts - easy
    #beasts health bar - hard
    #instructions - easy
    #hints - hard
    #some amount of story - easy
    #balance - a lot of testing
    #Finishing word list including maybe adding a themed one and full random one - easy to hard
    #Maybe a fully scripted story mode !!Last if everything goes well!! - hard

