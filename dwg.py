import random
from beasts import beast_snake, beast_spider

starting_hp = 50


def get_difficulty():
    """Asks the user to choose (e)asy, (m)edium, or (h)ard difficulty."""
    while True:
        choice = input("Choose difficulty (e)asy, (m)edium, (h)ard: ").strip().lower()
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
    word_length = beast_func()
    secret_word = get_word_by_length(word_file, word_length, used_words)

    reveal_by_length = {4: 2,}
    reveal_count = reveal_by_length.get(word_length, 1)

    unique_letters = list(set(secret_word))
    guessed_letters = set(random.sample(unique_letters, min(reveal_count, len(unique_letters))))

    while True:
        display = " ".join(letter if letter in guessed_letters else "_" for letter in secret_word)
        print(f"\nWORD: {display}")
        print(f"Guessed: {', '.join(sorted(guessed_letters))} | HP: {current_hp}")

        if "_" not in display:
            print(f"Correct! You defeated the beast! The word was {secret_word.upper()}.\n")
            return current_hp

        guess = input("Guess a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.")
        elif guess in guessed_letters:
            print(f"You already guessed '{guess}'!")
        else:
            guessed_letters.add(guess)
            if guess not in secret_word:
                current_hp -= 1
                print(f"Your attack missed and the beast countered! (-1 HP | {current_hp} HP left)")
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
        "easy": [beast_snake, beast_spider],
        "medium": [beast_snake, beast_spider],
        "hard": [beast_snake, beast_spider],
    }
    pick_counts = {
        "easy": 2,
        "medium": 2,
        "hard": 2,
    }

    selected_beasts = random.sample(difficulty_pools[difficulty], pick_counts[difficulty])
    current_hp = starting_hp
    used_words = set()

    for beast in selected_beasts:
        current_hp = play_round(beast, current_hp, used_words, "words.txt")
        if current_hp <= 0:
            print_game_over()
            return

    print_victory(current_hp)