import random
from beasts import beast_snake, beast_spider, beast_dragon, beast_shadow, beast_trolls, beast_ghosts, beast_weapons,beast_skeleton

starting_hp = 30
player_hit_messages = [
    "Your blade finds a gap in the beast's armor, landing a solid blow!",
    "You channel a surge of arcane energy, blasting the creature back!",
    "A swift strike catches the monster off guard!",
    "Your weapon glows with ancient runes as it cleaves into the beast!",
    "You lunge forward, piercing the creature's defenses!",
    "Sparks fly as your weapon crashes heavily into the monster!",
    "You strike true, forcing the beast to stagger backward!",
    "A precise, critical hit wounds the creature deeply!",
    "Your attack breaks through the shadows, striking the beast dead-on!",
    "With a mighty swing, you deliver a crushing blow to the monster!"
]
beast_hit_messages = [
    "The beast lunges from the shadows, tearing through your defenses!",
    "A massive claw swipes across, knocking you off balance!",
    "The creature unleashes a deafening roar before slamming into you!",
    "Razor-sharp fangs sink into your armor, dealing a heavy blow!",
    "The monster whips its tail with blinding speed, striking you squarely!",
    "A burst of dark energy erupts from the beast, scorching your armor!",
    "The creature's relentless assault breaks through your guard!",
    "With terrifying strength, the beast hurls you backward against the stone!",
    "Venomous talons rake across your shield, jarring you to the bone!",
    "The monster capitalizes on your misstep, delivering a crushing strike!"
]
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
            !!If you cant figure it out type hint to reveal a letter!!
                  !!Guess the word to defeat the beast!!
          !!Defeat all the beasts in your chosen difficulty to escape!!
                     !!All words are fantasy themed!!"""
    print(title)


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
        print("           Invalid choice. Please type (e)asy, (m)edium, or (h)ard.")


def choose_beasts(difficulty):
    """Selects beasts based on difficulty and runs the encounter."""
    difficulty_pools = {
        "easy": [beast_snake, beast_spider, beast_ghosts],
        "medium": [beast_trolls, beast_weapons, beast_skeleton],
        "hard": [beast_shadow, beast_dragon],
    }
    pick_counts = {
        "easy": {"easy": 2, "medium": 1},
        "medium": {"easy": 2, "medium": 2},
        "hard": {"easy": 2, "medium": 1, "hard": 2},
    }

    selected_beasts = []
    for tier, count in pick_counts[difficulty].items():
        selected_beasts.extend(random.sample(difficulty_pools[tier], count))

    current_hp = starting_hp
    used_words = set()
    total_beasts = len(selected_beasts)
    beasts_defeated = 0
    total_wrong = 0
    total_hints = 0

    for beast in selected_beasts:
        current_hp, round_wrong, round_hints = play_round(beast, current_hp, used_words, "words.txt")
        total_wrong += round_wrong
        total_hints += round_hints

        if current_hp <= 0:
            print_game_over(difficulty, beasts_defeated, total_beasts, total_wrong, total_hints)
            return

        beasts_defeated += 1

    print_victory(difficulty, current_hp, beasts_defeated, total_beasts, total_wrong, total_hints)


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
    """Runs a single beast encounter and returns (remaining_hp, wrong_guesses, hints_used)."""
    word_length, min_dmg, max_dmg = beast_func()
    secret_word = get_word_by_length(word_file, word_length, used_words)

    reveal_by_length = {4: 2, 5: 2, 6: 3, 7: 3}
    reveal_count = reveal_by_length.get(word_length, 1)

    unique_letters = list(set(secret_word))
    guessed_letters = set(random.sample(unique_letters, min(reveal_count, len(unique_letters))))
    hint_cost = 5
    round_wrong = 0
    round_hints = 0

    while True:
        display = " ".join(letter if letter in guessed_letters else "_" for letter in secret_word)
        wrong_guesses = sorted(letter for letter in guessed_letters if letter not in secret_word)

        print(f"\nWORD: {display}")
        print(f"Wrong guesses: {', '.join(wrong_guesses) if wrong_guesses else 'None'} | HP: {current_hp}")

        if "_" not in display:
            print(f"{random.choice(defeat_messages)} The word was {secret_word.upper()}.\n")
            input("Press enter to continue")
            return current_hp, round_wrong, round_hints

        raw_guess = input(f"Guess a letter or type hint ({hint_cost} HP): ")
        if raw_guess.strip().lower() == "hint":
            unrevealed = [letter for letter in set(secret_word) if letter not in guessed_letters]

            if len(unrevealed) <= 1:
                print("You cannot use a hint when only 1 letter is left!")
            elif current_hp <= hint_cost:
                print(f"You have {current_hp} HP or less—a {hint_cost} HP hint would kill you!")
            else:
                hint_letter = random.choice(unrevealed)
                guessed_letters.add(hint_letter)
                current_hp -= hint_cost
                round_hints += 1
                print(f"Hint revealed '{hint_letter.upper()}' for {hint_cost} HP!")
                hint_cost += 5
            continue

        guess = raw_guess.strip().lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.")
        elif guess in guessed_letters:
            print(f"You already guessed '{guess}'!")
        else:
            guessed_letters.add(guess)
            if guess not in secret_word:
                rand_dmg = random.randint(min_dmg, max_dmg)
                current_hp -= rand_dmg
                round_wrong += 1
                print(f"{random.choice(beast_hit_messages)} (-{rand_dmg}HP | {current_hp} HP left)")
                if current_hp <= 0:
                    return 0, round_wrong, round_hints
            else:
                print(f"{random.choice(player_hit_messages)}")


def print_run_summary(difficulty, remaining_hp, defeated, total_beasts, wrong_guesses, hints_used):
    """Prints the end-of-run statistics box."""
    print("========================================")
    print("              RUN SUMMARY               ")
    print("========================================")
    print(f"  Difficulty      : {difficulty.capitalize()}")
    print(f"  Beasts Defeated : {defeated} / {total_beasts}")
    print(f"  Remaining HP    : {remaining_hp} / {starting_hp}")
    print(f"  Wrong Guesses   : {wrong_guesses}")
    print(f"  Hints Used      : {hints_used}")
    print("========================================\n")


def print_victory(difficulty, remaining_hp, defeated, total_beasts, wrong_guesses, hints_used):
    """Prints the Victory ASCII banner and run summary."""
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
    print_run_summary(difficulty, remaining_hp, defeated, total_beasts, wrong_guesses, hints_used)


def print_game_over(difficulty, defeated, total_beasts, wrong_guesses, hints_used):
    """Prints the Game Over ASCII banner and run summary."""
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
    print_run_summary(difficulty, 0, defeated, total_beasts, wrong_guesses, hints_used)