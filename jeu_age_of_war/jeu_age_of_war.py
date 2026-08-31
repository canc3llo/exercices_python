import random

WIDTH = 1500
HEIGHT = 900

argent = 1000

bouton_1 = Rect((140, 35), (50, 50))  # position(x, y), taille(x, y)
bouton_2 = Rect((140, 95), (50, 50))
bouton_3 = Rect((140, 155), (50, 50))

soldat = []
ennemi = []

temps = 0

camera = 0

def update():
    global camera, temps
    temps += 1
    screen.fill((24, 46, 128))
    screen.blit("background", (0 - camera, 0))
    screen.blit("grotte", (0 - camera, 400))
    screen.blit("grotte_ennemi", (2700 - camera, 500))

    screen.draw.text(f"${argent}", (50, 50), color="black", fontsize=40)

    screen.draw.filled_rect(bouton_1, (34, 170, 35))   # afficher bouton + couleur
    screen.draw.filled_rect(bouton_2, (170, 134, 35))
    screen.draw.filled_rect(bouton_3, (170, 34, 35))


    if keyboard.left:
        camera -= 10
    elif keyboard.right:
        camera += 10

    if camera <= 0:
        camera = 0
    elif camera >= 1500:
        camera = 1500

    afficher_avancer()
    spawn_ennemi()
    collisions()


def on_mouse_down(pos):
    global argent
    if bouton_1.collidepoint(pos):  #bouton_1
        if argent >= 100:
            spawn(1)
            argent -= 100

    if bouton_2.collidepoint(pos):  #bouton_2
        if argent >= 200:
            spawn(2)
            argent -= 200

    if bouton_3.collidepoint(pos):  #bouton_3
        if argent >= 400:
            spawn(3)
            argent -= 400

def spawn(nr):
    if nr == 1:
        s = Actor("soldat_lezard")
        s.vie = 1
    elif nr == 2:
        s = Actor("tire_true")
        s.vie = 2
    elif nr == 3:
        s = Actor("dino")
        s.vie = 4

    s.x = 250
    s.avancer = s.x
    s.y = 625
    soldat.append(s)

def afficher_avancer():
    for i in soldat:
        i.draw()
        i.avancer += 1
        i.x = i.avancer - camera

    for i in ennemi:
        i.draw()
        i.reculer -= 1
        i.x = i.reculer - camera


def spawn_ennemi():
    if temps % 300 == 0:
        aleatoire = random.randint(1, 3)

        if aleatoire == 1:
            s = Actor("enemie")
            s.vie = 1
        elif aleatoire == 2:
            s = Actor("tire")
            s.vie = 2
        elif aleatoire == 3:
            s = Actor("dino_rouge")
            s.vie = 4

        s.x = 2750
        s.reculer = s.x
        s.y = 625
        ennemi.append(s)

def collisions():
    global soldat, ennemi, argent

    for s in soldat[:]:
        for e in ennemi[:]:
            if s.colliderect(e):

                temp = s.vie
                s.vie -= e.vie
                e.vie -= temp

                if s.vie <= 0:
                    soldat.remove(s)
                if e.vie <= 0:
                    ennemi.remove(e)
                    argent += 200

                break















