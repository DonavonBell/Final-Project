########################################################
# Task: Escape the Dungeon (Word Game)
# Author: -->Donavon Bell<--
# Date: -->11/27/2026<--
# Last update 12/2/2026
# Version V0.2
# Filename: main.py
# Folder: Final_Project_Donavon_Bell
#########################################################
#V0.2Changes
#Changes include 6 new beasts and a rework in word balnce including addind around 30 more words of various sizes.
#Added an intro screen with instructions of how to play
#Reworded the difficulty text
#Fixed the reveals to work with other lengths
#Lowered health to 40
#added a random dmg system so beasts can deal dmg in a range scaling with the harder beasts
#easy is now 3 beasts, medium is now 4 beasts and hard is 5
#reworked how beasts are chosen
#Beasts are now assigned a tier
#each difficulty now choses X amount of beasts from each tier 
#this avoids a issue where adding more beasts would dilute the pool of beasts causing some runs to have to many hard or to many easy
#added 9 more new defeat texts for defeating beasts 
########################################################

from dwg import get_difficulty, choose_beasts, title_card


def main():
    first_run = True
    while True:
        if first_run:
            title_card()
            first_run = False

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
    #more beasts - easy
    #beasts health bar - hard
    #hints - hard
    #some amount of story - easy
    #balance - a lot of testing
    #Finishing word list including maybe adding a themed one and full random one - easy to hard
    #Maybe a fully scripted story mode !!Last if everything goes well!! - hard

