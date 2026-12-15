# transforms
transform quiet:
    ease 0.15 zoom 0.8

transform talking:
    ease 0.15 zoom 0.88

# talker bigger animation
init -1 python:
    sprite_pos = {"boy1": "left", "boy2": "right"}

    def talk_cb(who):
        def cb(event, **kwargs):
            if event != "begin":
                return
            positions = {"left": left, "right": right}
            for tag, pos in sprite_pos.items():
                if renpy.showing(tag):
                    size = talking if tag == who else quiet
                    attrs = renpy.get_attributes(tag) or ()
                    renpy.show((tag,) + tuple(attrs), at_list=[positions[pos], size])
        return cb

# characters
define j = Character("Jordan", callback=talk_cb("boy1"))
define o = Character("Otis", callback=talk_cb("boy2"))
define m = Character("DS Margaret Brooks")

# image biggers
image smp_hallway22_day2 = Transform("smp_hallway22_day2.png", size=(1920, 1080))
image smp2_sp1_day3 = Transform("smp2_sp1_day3.png", size=(1920, 1080))
image bg black = Transform("black.png", size=(1920, 1080))

# the game starts here
label start:
    scene smp2_sp1_day3
    $ preferences.text_cps = 40
    play music "start.mp3" volume 0.3
    m "Tobias Finch was murdered on the 7th of October, 1993 at Ashcombe College."
    m "He was drowned in the school swimming pool. His body was found by a group of runners at 6:00 AM."
    m "His death was likely at 2:00 AM, and he was last seen around 11:00 PM at a party."
    m "He had restraint bruising and head and neck trauma."
    m "High levels of alcohol were also found in his system, even though he was reported to never drink."
    m "I had my whole police department on the case, but after three years, no progress had been made."
    m "Tobias was liked by everybody, and no leads ever showed up."
    m "So I made the decision to close the case."
    m "DS Margaret Brooks, 1st November 1996."
    stop music
    scene bg black
    $ preferences.text_cps = 10
    "10 years later..."
    $ preferences.text_cps = 50
    play music "background_music.mp3" volume 0.3
    scene smp_hallway22_day2
    show boy1 at left, quiet
    show boy2 at right, quiet
    j "Half yearlies are coming up."
    j "Have you been studying?"
    o "..."
    j "Otis?"
    o "Yeah!"
    "Otis quickly jolts up from sleeping."
    j "Are you alright? You look really tired."
    o "I just didn't get much sleep last night."
    j "Why?"
    o "I was studying."
    o "If I don't get above 40 percent this term, I'm kicked out of Ashcombe College."
    j "What?"
    j "Why didn't you tell me?"
    o "I just found out yesterday."
    o "So I gotta lock in."
    j "Well if you need any help, I'm here."
    o "Thanks."
    j "Do you know what we have next?"
    o "Science I think."
    j "Okay."
    "You and Otis walk to class"
    scene smp_classroom1_day1

    return