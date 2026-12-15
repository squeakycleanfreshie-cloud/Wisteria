define m = Character("DS Margaret Brooks")
define j = Character("Jordan")
define o = Character("Otis")

image bg paper = Transform("paper.png", size=(1920, 1080))
image bg black = Transform("black.png", size=(1920, 1080))

label start:
    scene bg paper
    $ preferences.text_cps = 40
    m "Tobias Finch was murdered on the 7th of October, 1993 at Ashcombe College"
    m "He was drowned in the school lake. His body was found by a group of runners at 6:00 AM."
    m "His death was likely at 2:00 AM, and he was last seen around 11:00 PM at a party."
    m "He had restraint bruising and head and neck trauma."
    m "High levels of alcohol were also found in his system, even though he was reported to never drink."
    m "I had my whole police department on the case, but after three years, no progress had been made."
    m "Tobias was liked by everybody, and no leads ever showed up."
    m "So I made the decision to close the case."
    m "DS Margaret Brooks, 1st November 1996."

    scene bg black
    $ preferences.text_cps = 10
    "10 years later..."

    $ preferences.text_cps = 50
    return
