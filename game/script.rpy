# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define a = Character("Agustina")


# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg garden

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show agustina smile

    # These display lines of dialogue.

    a "Hi there!"

    menu:
        a "Which of all my important nothings shall I tell you first?"

        "about happiness":
            jump happiness
        
        "about books":
            jump books
    
    return

label happiness:
    a "Know your own happiness. You want nothing but patience- or give it a more fascinating name, call it hope."

    return

label books:
    a "I declare after all there is no enjoyment like reading! How much sooner one tires of anything than of a book!"

    # This ends the game.

    return
