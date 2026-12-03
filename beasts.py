def beast_snake():
    """Prints the basilisk art/intro and returns (word_length, min_dmg, max_dmg)."""
    print(r"""          
                         (,,(,               
                      (,'     `/                     
                  ,  ,'  ,--.  `,                                 
                   `{', {    \  :                                     
                     V,,'    /  /                                      
                     |;;    /  ,' ,---.    ,---.      ,                    
                     \;'   /  ,' /  _  \  /  _  \   ,'/                    
                           \   `'  / \  `'  / \  `.' /                     
                            `.___,'   `.__,'   `.__,'  """)
    print("A wild basilisk has appeared!")
    return 5, 1, 2


def beast_spider():
    """Prints the spider art/intro and returns (word_length, min_dmg, max_dmg)."""
    print(r"""     ____                      ,
          /---.'.__             ____//
               '--.\           /.---'
          _______  \\         //
        /.------.\  \|      .'/  ______
       //  ___  \ \ ||/|\  //  _/_----.\__
      |/  /.-.\  \ \:|< >|// _/.'..\   '--'
         //   \'. | \'.|.'/ /_/ /  \\
        //     \ \_\/" ' ~\-'.-'    \\
       //       '-._| : : |'-.__     \\
      //           (/'==='\)'-._\     ||
      ||                        \\    \|
      ||                         \\    '
      |/                          \\
                                   ||
                                   ||
                                   \\
                                    ' """)
    print("A huge spider is blocking your path!")
    return 4, 1, 2


def beast_dragon():
    """Prints the dragon art/intro and returns (word_length, min_dmg, max_dmg)."""
    print(r"""                                             __----~~~~~~~~~~~------___
                                        .  .   ~~//====......          __--~ ~~
                        -.            \_|//     |||\\  ~~~~~~::::... /~
                    ___-==_       _-~o~  \/    |||  \\            _/~~-
            __---~~~.==~||\=_    -_--~/_-~|-   |\\   \\        _/~
        _-~~     .=~    |  \\-_    '-~7  /-   /  ||    \      /
        .~       .~       |   \\ -_    /  /-   /   ||      \   /
        /  ____  /         |     \\ ~-_/  /|- _/   .||       \ /
        |~~    ~~|--~~~~--_ \     ~==-/   | \~--===~~        .\
                '         ~-|      /|    |-~\~~       __--~~
                            |-~~-_/ |    |   ~\_   _-~            /\
                                /  \     \__   \/~                \__
                            _--~ _/ | .-~~____--~-/                  ~~==.
                            ((->/~   '.|||' -_|    ~~-/ ,              . _||
                                        -_     ~\      ~~---l__i__i__i--~~_/
                                        _-~-__   ~)  \--______________--~~
                                    //.-~~~-~_--~- |-------~~~~~~~~
                                            //.-~~~--\ """)
    print("The Mighty Dragon is blocking your exit!")
    return 7, 1, 5


def beast_shadow():
    """Prints the shadow art/intro and returns (word_length, min_dmg, max_dmg)."""
    print(r"""     ,____
                   |---.\
           ___     |    `
          / .-\  ./=)
         |  |"|_/\/|
         ;  |-;| /_|
        / \_| |/ \ |
       /      \/\( |
       |   /  |` ) |
       /   \ _/    |
      /--._/  \    |
      `/|)    |    /
        /     |   |
      .'      |   |
     /         \  |
    (_.-.__.__./  /""")
    print("A shadowy figure appears before you!")
    return 6, 1, 4


def beast_trolls():
    """Prints the troll art/intro and returns (word_length, min_dmg, max_dmg)."""
    print(r"""
            _.------.                        .----.__
           /         \_.       ._           /---.__  \
          |  O    O   |\\___  //|          /       `\ |
          |  .vvvvv.  | )   `(/ |         | o     o  \|
          /  |     |  |/      \ |  /|   ./| .vvvvv.  |\
         /   `^^^^^'  / _   _  `|_ ||  / /| |     |  | \
       ./  /|         | O)  O   ) \|| //' | `^vvvv'  |/\\
      /   / |         \        /  | | ~   \          |  \\
      \  /  |        / \ Y   /'   | \     |          |   ~
       `'   |  _     |  `._/' |   |  \     7        /
         _.-'-' `-'-'|  |`-._/   /    \ _ /    .    |
    __.-'            \  \   .   / \_.  \ -|_/\/ `--.|_
 --'                  \  \ |   /    |  |              `-
                       \uU \UU/     |  /   :F_P:""")
    print("Ambush! A pack of trolls jumps out from around the corner!")
    return 5, 1, 3


def beast_ghosts():
    """Prints the ghost swarm art/intro and returns (word_length, min_dmg, max_dmg)."""
    print(r"""
                      .-.
         heehee      /aa \_
                   __\-  / )                 .-.
         .-.      (__/    /        haha    _/oo \
       _/ ..\       /     \               ( \v  /__
      ( \  u/__    /       \__             \/   ___)
       \    \__)   \_.-._._   )  .-.       /     \
       /     \             `-`  / ee\_    /       \_
    __/       \               __\  o/ )   \_.-.__   )
   (   _._.-._/     hoho     (___   \/           '-'
jgs '-'                        /     \
                             _/       \    teehee
                            (   __.-._/""")
    print("As you travel down a hallway, a swarm of ghosts starts to haunt you!")
    return 4, 1, 2


def beast_weapons():
    """Prints the spectral weapons art/intro and returns (word_length, min_dmg, max_dmg)."""
    print(r"""
      /\         \_              _/        ,:\      /:.
     // \        ] --__________-- [       //  \_()_/  \\
     || |        |       ||       |      ||   |    |   ||
     || |        \       ||       /      ||   |    |   ||
     || |         [      ||      ]       ||   |____|   ||
     || |         |______||______|        \\  / || \  //
     || |         |------..------|         `:/  ||  \;'
     || |         ]      ||      [              ||
  __ || | __       \     ||     /               ||
 /___||_|___\       [    ||    ]                XX
      ww            \    ||    /                XX
      MM             [   ||   ]                 XX
     _MM_             \__||__/                  XX
    (&<>&)               --                     OO                      
""")
    print(
        "You approach a pile of weapons on the ground looking "
        "for anything to assist, and get attacked by a set of spectral weapons!"
    )
    return 5, 1, 4


def beast_skeleton():
    """Prints the skeleton art/intro and returns (word_length, min_dmg, max_dmg)."""
    print(r"""
      .-.             .-.             .-.
     (o.o)           (o.o)           (o.o)
      |=|             |=|             |=|
     __|__           __|__           __|__
   //.=|=.\\       //.=|=.\\       //.=|=.\\
  // .=|=. \\     // .=|=. \\     // .=|=. \\
  \\ .=|=. //     \\ .=|=. //     \\ .=|=. //
   \\(_=_)//       \\(_=_)//       \\(_=_)//
    (:| |:)         (:| |:)         (:| |:)
     || ||           || ||           || ||
     () ()           () ()           () ()
     || ||           || ||           || ||
     || ||           || ||           || ||
    ==' '==         ==' '==         ==' '==  
""")
    print("As you turn the corner, you hear a click on the ground—a door opens behind you revealing 3 skeletons!")
    return 6, 1, 3