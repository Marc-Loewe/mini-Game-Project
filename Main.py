from turtle import Screen, Turtle, onscreenclick, mainloop
import os
import Objects

# Grundsetup
screen = Screen()
screen.setup(1920, 1080)
screen.title("Labbomb")
screen.tracer(0)

# Szenen-Konstanten
SCENE_LOBBY = "lobby"
SCENE_LABOR = "labor"
SCENE_BOMB = "bomb"

current_scene = SCENE_LOBBY
popup_active = False
code_aktiv = False
eingegebener_code = ""
inventar = []

# Bildpfade
IMG_PATH = "Bilder"

def img(name):
    return os.path.join(IMG_PATH, name)

DESKTOP_IMG = img("Desktop.gif")
TV_IMG = img("TV.gif")
GLASS_IMG = img("Glass.gif")
SCHLUESSEL_IMG = img("Schluessel.gif")
LOBBY_IMG = img("SzeneLobby.gif")
BOMB_IMG = img("SzeneBomb.gif")
LABOR_IMG = img("SzeneLabor.gif")

for shape in [DESKTOP_IMG, TV_IMG, GLASS_IMG, SCHLUESSEL_IMG, LOBBY_IMG, BOMB_IMG, LABOR_IMG]:
    screen.addshape(shape)

# Szene-Turtle
scene_turtle = Turtle()
scene_turtle.penup()
scene_turtle.goto(0, 0)

# Inventar-Turtle
inventar_icon = Turtle()
inventar_icon.penup()
inventar_icon.hideturtle()

# Popup-Turtle
popup_turtle = Turtle()
popup_turtle.penup()
popup_turtle.hideturtle()

# Countdown-Turtle
countdown_turtle = Turtle()
countdown_turtle.penup()
countdown_turtle.hideturtle()
count = 60
countdown_active = True  # Flag, um den Countdown zu steuern

def show_game_over():
    screen.clear()
    # Game Over Nachricht anzeigen
    countdown_turtle.setpos(0, 0)
    countdown_turtle.pencolor("red")
    countdown_turtle.write("GAME OVER", align="center", font=("Arial", 60, "bold"))
    screen.update()

def show_bomb_disarmed():
    screen.clear() 
    # Nachricht anzeigen, dass die Bombe entschärft wurde
    countdown_turtle.setpos(0, 0)
    countdown_turtle.pencolor("green")
    countdown_turtle.write("BOMBE ENTSCHÄRFT!", align="center", font=("Arial", 60, "bold"))
    screen.update()

    # Timer-Turtle komplett entfernen
    countdown_turtle.hideturtle()

def countdown():
    global count, countdown_active
    if not countdown_active:
        return  # Countdown stoppen, wenn das Spiel gewonnen oder verloren ist
    
    countdown_turtle.clear()
    countdown_turtle.setpos(0, 400)
    countdown_turtle.pencolor("red")
    countdown_turtle.write(count, align="center", font=("Arial", 70, "bold"))

    if count > 0:
        count -= 1
        screen.update()
        screen.ontimer(countdown, 1000)
    else:
        show_game_over()

# Szenenwechsel
def show_scene(name):
    global current_scene
    current_scene = name

    if name == SCENE_LOBBY:
        scene_turtle.shape(LOBBY_IMG)

    elif name == SCENE_LABOR:
        scene_turtle.shape(LABOR_IMG)
        if "schluessel" in inventar:
            inventar.remove("schluessel")
            update_inventar()

    elif name == SCENE_BOMB:
        scene_turtle.shape(BOMB_IMG)

    screen.update()

# Inventar aktualisieren
def update_inventar():
    inventar_icon.clear()
    inventar_icon.hideturtle()

    if "schluessel" in inventar:
        inventar_icon.shape(SCHLUESSEL_IMG)
        inventar_icon.goto(800, 0)
        inventar_icon.showturtle()

    screen.update()

# Popup-System
def show_popup(image):
    global popup_active
    popup_active = True
    popup_turtle.shape(image)
    popup_turtle.goto(0, 0)
    popup_turtle.showturtle()
    screen.update()

def hide_popup():
    global popup_active
    popup_active = False
    popup_turtle.clear()
    popup_turtle.hideturtle()
    screen.update()

# Bomben-Code-System 
eingegebener_code = ""
code_aktiv = False
RICHTIGER_CODE = "4782"

def starte_code_eingabe():
    global eingegebener_code, code_aktiv
    eingegebener_code = ""
    code_aktiv = True
    print("BOMBE: Gib den 4-stelligen Code mit den Zahlentasten (1-9) ein")

def taste(ziffer):
    global eingegebener_code, code_aktiv

    if not code_aktiv:
        return

    if len(eingegebener_code) < 4:
        eingegebener_code += ziffer
        print("Code:", "*" * len(eingegebener_code))

        if len(eingegebener_code) == 4:
            if eingegebener_code == RICHTIGER_CODE:
                print("BOMBE ENTSCHÄRFT!")
                show_bomb_disarmed()  # Zeige "Bombe entschärft!" Nachricht
                global countdown_active
                countdown_active = False  # Stoppe den Countdown, wenn die Bombe entschärft wurde
            else:
                print("Falscher Code!")
            eingegebener_code = ""
            code_aktiv = False

# Einzelne Tastenzuordnung 1–9
def taste_1(): taste("1")
def taste_2(): taste("2")
def taste_3(): taste("3")
def taste_4(): taste("4")
def taste_5(): taste("5")
def taste_6(): taste("6")
def taste_7(): taste("7")
def taste_8(): taste("8")
def taste_9(): taste("9")

screen.onkeypress(taste_1, "1")
screen.onkeypress(taste_2, "2")
screen.onkeypress(taste_3, "3")
screen.onkeypress(taste_4, "4")
screen.onkeypress(taste_5, "5")
screen.onkeypress(taste_6, "6")
screen.onkeypress(taste_7, "7")
screen.onkeypress(taste_8, "8")
screen.onkeypress(taste_9, "9")

screen.listen()

# Click-Handling
def on_click(x, y):
    if current_scene == SCENE_LOBBY:
        Objects.klick_regal(x, y, current_scene, inventar)
        neue_szene = Objects.klick_eisentuer(x, y, current_scene, inventar)
        if neue_szene:
            show_scene(neue_szene)
        update_inventar()

    elif current_scene == SCENE_LABOR:
        if popup_active:
            hide_popup()
        else:
            objekt = Objects.klick_labor(x, y, current_scene)
            if objekt == "desktop":
                show_popup(DESKTOP_IMG)
            elif objekt == "tv":
                show_popup(TV_IMG)
            elif objekt == "glass":
                show_popup(GLASS_IMG)
            elif objekt == "bomb":
                show_scene(SCENE_BOMB)

    elif current_scene == SCENE_BOMB:
        objekt = Objects.klick_bomb_szene(x, y, current_scene)
        if objekt == "labor":
            show_scene(SCENE_LABOR)
        elif objekt == "bombe":
            starte_code_eingabe()

# Start
onscreenclick(on_click)
show_scene(SCENE_LOBBY)
screen.listen()
countdown()
mainloop()
