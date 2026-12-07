########################################################
# Task: Escape the Dungeon (Word Game)
# Author: -->Donavon Bell<--
# Date: -->11/27/2026<--
# Last update 12/6/2026
# Version V0.3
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
#V0.3 Changes
#Added 10 lines of text each for when player hits beast and beast hits player
#After defeating a beast will now ask to press any key to move on.
#lowerd health to 30
#Added a hint system which reveals a letter and cost 5 stacking hp to use
#updated play again logic so it dosnt close on typo 
#filterd out correct guesses and hints from the display so it only shows wrong guesses
#reordered code in dwg.py to be more in line with how it runs
#added a run summory box showing Difficulty, Beasts Defeated, Remaining HP, Wrong Guesses and Hints Used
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

        while True:
            again = input("Play again? (y/n): ").strip().lower()
            if again in ("y", "yes"):
                break
            if again in ("n", "no"):
                print("Thanks for playing!")
                return
            print("Invalid choice. Please type y or n.")


if __name__ == "__main__":
    main()


    # Things to do.
    #rng events system -easy
    #more beasts - easy
    #beasts health bar - hard
    #some amount of story - easy
    #balance - a lot of testing
    #Finishing word list including maybe adding a themed one and full random one - easy to hard
    #Maybe a fully scripted story mode !!Last if everything goes well!! - hard

