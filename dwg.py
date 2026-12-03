import random
from beasts import beast_snake, beast_spider, beast_dragon, beast_shadow, beast_trolls, beast_ghosts, beast_weapons,beast_skeleton

starting_hp = 40

defeat_messages = [
                "Correct! You struck the final blow and defeated the beast!",
                "Victory! The beast collapses into the shadows!",
                "Well done! Your blade pierces the monster's armor and ends the fight!",
                "Triumph! The beast lets out a final roar before falling!",
                "Incredible! You outsmarted the creature and claimed victory!",
                "Success! The monster retreats back into the dark depths!",
                "Direct hit! The beast crumbles to dust at your feet!",
                "You survived the ambush and vanquished your foe!",
                "Masterful! One decisive strike finishes the battle!",
                "The dungeon echoes with your victory as the beast falls!",
            ]


def get_difficulty():
    """Asks the user to choose (e)asy, (m)edium, or (h)ard difficulty."""
    while True:
        choice = input(f"\n           Please choose your difficulty (e)asy, (m)edium, (h)ard: ").strip().lower()
        if choice in ("e", "easy"):
            return "easy"
        if choice in ("m", "medium"):
            return "medium"
        if choice in ("h", "hard"):
            return "hard"
        print("Invalid choice. Please type (e)asy, (m)edium, or (h)ard.")


def get_word_by_length(filename, target_length, used_words):
    """Grabs a random unused word matching target_length from word list."""
    with open(filename, "r") as file:
        unique_words = {
            line.strip().lower()
            for line in file
            if len(line.strip()) == target_length and line.strip().isalpha()
        }

    available_words = list(unique_words - used_words)
    chosen_word = random.choice(available_words)
    used_words.add(chosen_word)
    return chosen_word


def play_round(beast_func, current_hp, used_words, word_file="words.txt"):
    """Runs a single beast encounter and returns the player's remaining HP."""
    word_length, min_dmg, max_dmg = beast_func()
    secret_word = get_word_by_length(word_file, word_length, used_words)

    reveal_by_length = {4: 2,5: 2,6: 3,7: 3,}
    reveal_count = reveal_by_length.get(word_length, 1)

    unique_letters = list(set(secret_word))
    guessed_letters = set(random.sample(unique_letters, min(reveal_count, len(unique_letters))))

    while True:
        display = " ".join(letter if letter in guessed_letters else "_" for letter in secret_word)
        print(f"\nWORD: {display}")
        print(f"Guessed: {', '.join(sorted(guessed_letters))} | HP: {current_hp}")

        if "_" not in display:
            
            print(f"{random.choice(defeat_messages)} The word was {secret_word.upper()}.\n")
            return current_hp

        guess = input("Guess a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.")
        elif guess in guessed_letters:
            print(f"You already guessed '{guess}'!")
        else:
            guessed_letters.add(guess)
            if guess not in secret_word:
                rand_dmg = random.randint(min_dmg, max_dmg)
                current_hp -= rand_dmg
                print(f"Your attack missed and the beast countered! (-{rand_dmg}HP | {current_hp} HP left)")
                if current_hp <= 0:
                    return 0


def print_game_over():
    """Prints the Game Over ASCII banner."""
    print("Game Over! You have failed to escape!")
    print(r"""    .     ,      ~        .         ,       ~      .    ,
       ,      .      ,       ~         .       ,     ~
   ~      ___    _    ___  _     ___  ___        .
     .   | __|  /_\  |_ _|| |   | __||   \     ,
  ,      | _|  / _ \  | | | |__ | _| | |) |       ~
     ~   |_|  /_/ \_\|___||____||___||___/     .
   ,      .       ,      ~        .        ,      ~      ,
      .       ~      ,       .        ~        ,      .
""")


def print_victory(remaining_hp):
    """Prints the Victory ASCII banner."""
    print(f"Victory! You survived all beasts and escaped the dungeon with {remaining_hp} HP left!")
    print(r"""    *     .      +        *         .       +      *    .
       .      *      .       +         *       .     +
   +      __   __ ___  ___  _____  ___   ___ __   __     *
     *    \ \ / /|_ _|/ __||_   _|/ _ \ | _ \\ \ / /   .
  .        \ V /  | || (__   | | | (_) ||   / \ V /       +
     +      \_/  |___|\___|  |_|  \___/ |_|_\  |_|     *
   .      *       .      +        *        .      +      .
      *       +      .       *        +        .      *
""")


def choose_beasts(difficulty):
    """Selects beasts based on difficulty and runs the encounter."""
   
    difficulty_pools = {
        "easy": [beast_snake, beast_spider, beast_ghosts],
        "medium": [beast_trolls,beast_weapons,beast_skeleton],
        "hard": [beast_shadow, beast_dragon,],
    }
    pick_counts = {
        "easy": {"easy": 3},
        "medium": {"easy": 2, "medium": 2},
        "hard": {"easy": 2, "medium": 1, "hard": 2},
    }

    selected_beasts = []
    for tier, count in pick_counts[difficulty].items():
        selected_beasts.extend(random.sample(difficulty_pools[tier], count))


    current_hp = starting_hp
    used_words = set()

    for beast in selected_beasts:
        current_hp = play_round(beast, current_hp, used_words, "words.txt")
        if current_hp <= 0:
            print_game_over()
            return

    print_victory(current_hp)


def title_card():
    title = r""" 
                     ___  ___   ___   _   ___  ___ 
                    | __|/ __| / __| /_\ | _ \| __|
                    | _| \__ \| (__ / _ \|  _/| _| 
                    |___||___/ \___/_/ \_\_|  |___|
                             _____ _  _ ___       
                            |_   _| || | __|      
                              | | | __ | _|       
                              |_| |_||_|___|      
                     ___  _   _ _  _  ___ ___  ___  _  _ 
                    |   \| | | | \| |/ __| __|/ _ \| \| |
                    | |) | |_| | .` | (_ | _|| (_) | .` |
                    |___/ \___/|_|\_|\___|___|\___/|_|\_|
                      !!Welcome to Escape the Dungeon!!
                              !!Instructions!!
      !!Attempt to guess the word letter by letter before your hp runs out!!
                  !!Guess the word to defeat the beast!!
          !!Defeat all the beasts in your chosen difficulty to escape!!
                     !!All words are fantasy themed!!"""
    print(title)