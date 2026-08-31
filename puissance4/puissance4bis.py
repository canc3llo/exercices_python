import turtle

joueur = 1

game = [[0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0]]

for i in range(6):
        print(game[i])

screen = turtle.Screen()
screen.setup(500, 500)

crayon = turtle.Turtle()
crayon.hideturtle()

for i in range(6):
    for j in range(7):
        if game[i][j] == 0:
            crayon.up()
            crayon.goto(j*50 - 175, -i*50 + 150)
            crayon.down()
            crayon.circle(25)
        


while (1):
    essai = 100
    while essai > 6 or essai < 0:
        print("Joueur", joueur)
        essai = int(input("dans quelle rangé veux-tu placer ton jeton ? (0-6) "))

    for i in range(5, -1, -1):
        if game[i][essai] == 0:
            game[i][essai] = joueur
            break
    
    for i in range(6):
        print(game[i])
    
    for i in range(6):
        for j in range(7):
            if game[i][j] == 1:
                crayon.up()
                crayon.goto(j*50 - 175, -i*50 + 150)
                crayon.down()
                crayon.begin_fill()
                crayon.fillcolor("red")
                crayon.circle(25)
                crayon.end_fill()
            if game[i][j] == 2:
                crayon.up()
                crayon.goto(j*50 - 175, -i*50 + 150)
                crayon.down()
                crayon.begin_fill()
                crayon.fillcolor("yellow")
                crayon.circle(25)
                crayon.end_fill()
    
    
    if joueur == 1:
        joueur = 2
    else:
        joueur = 1
