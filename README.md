# Escape the Dungeon (Word Game) V0.2

Guess the secret words to defeat dungeon beasts before your HP hits zero!

**Try it here:** https://donavonbell.github.io/Final-Project/

## How to Play

1. Pick a difficulty: **(e)asy**, **(m)edium**, or **(h)ard**.
2. Guess one letter per turn to uncover the hidden word.
3. Wrong guesses cost **HP**. Defeat every beast with HP left to win!

## Changelog
- Update V0.2
- #V0.2Changes
- #Changes include 6 new beasts and a rework in word balnce including addind around 30 more words of various sizes.
- #Added an intro screen with instructions of how to play
- #Reworded the difficulty text
- #Fixed the reveals to work with other lengths
- #Lowered health to 40
- #added a random dmg system so beasts can deal dmg in a range scaling with the harder beasts
- #easy is now 3 beasts, medium is now 4 beasts and hard is 5
- #reworked how beasts are chosen
- #Beasts are now assigned a tier
- #each difficulty now choses X amount of beasts from each tier 
- #this avoids a issue where adding more beasts would dilute the pool of beasts causing some runs to have to many hard or to many easy
- #added 9 more new defeat texts for defeating beasts 

- Update V0.3
- #Added 10 lines of text each for when player hits beast and beast hits player
- #After defeating a beast will now ask to press any key to move on.
- #lowerd health to 30
- #Added a hint system which reveals a letter and cost 5 stacking hp to use
- #updated play again logic so it dosnt close on typo 
- #filterd out correct guesses and hints from the display so it only shows wrong guesses
- #reordered code in dwg.py to be more in line with how it runs
- #added a run summory box showing Difficulty, Beasts Defeated, Remaining HP, Wrong Guesses and Hints Used

---

## Videos
- [Walkthrough Video](https://youtu.be/ayx2BKdY29A)
- [Demo Video](https://youtu.be/3oWSwf6226E)

## Citations
All beast art was found on [ASCII Art Archive](https://www.asciiart.eu/):

- [Snake](https://www.asciiart.eu/art/c848c08b0a8e2a24)
- [Spider](https://www.asciiart.eu/art/b8e97641f96b9be9)
- [Dragon](https://www.asciiart.eu/art/4da40a48b9ff5c5b)
- [Shadow](https://www.asciiart.eu/art/189a76353e2b07a6)
- [Skeleton](https://www.asciiart.eu/art/9c7cb4565bbb176b)
- [Trolls](https://www.asciiart.eu/art/ce2066ebc62cdd10)
- [Ghosts](https://www.asciiart.eu/art/c1e4f28c309a316c)
- [Sword](https://www.asciiart.eu/art/901deba5c77e8aa8)
- [Axe](https://www.asciiart.eu/art/b454d7c2484e5fa3)
- [Shield](https://www.asciiart.eu/art/7cb7099d0c1a1e18)
