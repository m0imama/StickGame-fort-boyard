import pygame as py

import chating

py.init()

def afficherBatonnets(screen, nbrBatonnets):
    imgBat = py.image.load("batonnet.png").convert()

    for i in range(nbrBatonnets):
        screen.blit(imgBat, (75+(i*18), screen.get_height()/2-imgBat.get_height()/2)) #-------------------------- a resoudre (actuellement 20 batonnets max)


def afficherJoueur(screen, police, players, actualPlayer):
    if not len(players) == 2:
        print("erreur nombre de joueur superieur a 2\nType de gameplay non supporter dans la versions graphique")
        py.quit()

    txtNameP1 = police.render(f"{players[0][0]}", True, (0, 0, 0))
    scoreP1 = police.render(f"Score:{players[0][1]}", True, (0, 0, 0))
    rectLabelP1 = py.Rect(0, 450, 100, 50)

    py.draw.rect(screen, py.Color(100, 100, 100, 100), rectLabelP1)
    screen.blit(txtNameP1, (10, 470))
    screen.blit(scoreP1, (10, 485))

    txtNameP2 = police.render(f"{players[1][0]}", True, (0, 0, 0))
    scoreP2 = police.render(f" Score:{players[1][1]}", True, (0, 0, 0))
    rectLabelP2 = py.Rect(400, 450, 100, 50)

    py.draw.rect(screen, py.Color(100, 100, 100, 100), rectLabelP2)
    screen.blit(txtNameP2, (410, 470))
    screen.blit(scoreP2, (400, 485))

    if not actualPlayer:
        py.draw.circle(screen, py.Color(255, 0, 0), (50, 450), 10)
    else:
        py.draw.circle(screen, py.Color(255, 0, 0), (450, 450), 10)


def afficherSelection(screen, nbrBatonnets, batonnetsSelectNumber):
    imgBatSelect = py.image.load("batonnet.png")
    imgBatSelect.fill(py.Color(255, 255, 255))

    for i in range(batonnetsSelectNumber):
            screen.blit(imgBatSelect, ((75-(i*18))+18*(nbrBatonnets-1), screen.get_height()/2-imgBatSelect.get_height()/2)) #-------------------------- a resoudre (actuellement 20 batonnets max)


def game(screen, clock, nbrBatonnets, police, players):

    table = py.image.load("table.png").convert()
    table = py.transform.scale(table, (screen.get_width(), screen.get_height()))
    batonnetsSelectNumber = 1
    actualPlayer = 0
    escapeTxt = police.render("press ESC for quit", True, (255, 255, 255))
    byeChat = ["Well job players", f"{players[0][0]} and {players[1][0]},Thanks for playing", "see you soon !"]
    game = True

    while game:
        if not py.mixer.music.get_busy():
            py.mixer.music.play()

        textNbrBatonnets = police.render(f"il reste {nbrBatonnets} batonnets", True, (0, 0, 0))

        if nbrBatonnets <= 0:
            players[actualPlayer][1] += 1
            game = False

        for event in py.event.get():
            if event.type == py.KEYDOWN:
                if event.key == py.K_ESCAPE:
                    chating.chating(screen, clock, police, byeChat)
                    py.quit()

                if event.key == py.K_F2: # debug option -------
                    nbrBatonnets = nbrBatonnets + 1
                if event.key == py.K_F1:
                    nbrBatonnets = nbrBatonnets - 1
                if event.key == py.K_F5:
                    players[0][1] -= 1
                if event.key == py.K_F6:
                    players[0][1] += 1
                if event.key == py.K_F7:
                    players[1][1] -= 1
                if event.key == py.K_F8:
                    players[1][1] += 1
                if event.key == py.K_q:
                    game = False

                if event.key == py.K_LEFT:
                    batonnetsSelectNumber += 1
                if event.key == py.K_RIGHT:
                    batonnetsSelectNumber -= 1
                if event.key == py.K_RETURN:
                    nbrBatonnets -= batonnetsSelectNumber
                    actualPlayer = not actualPlayer

        if batonnetsSelectNumber < 1:
            batonnetsSelectNumber = 1
        if batonnetsSelectNumber > 3:
            batonnetsSelectNumber = 3
        if nbrBatonnets == 2:
            if batonnetsSelectNumber > 2:
                batonnetsSelectNumber = 2
        if nbrBatonnets == 1:
            if batonnetsSelectNumber > 1:
                batonnetsSelectNumber = 1


        screen.blit(table, (0, 0))

        afficherBatonnets(screen, nbrBatonnets)
        afficherSelection(screen, nbrBatonnets, batonnetsSelectNumber)
        screen.blit(textNbrBatonnets, ((screen.get_width()//2)-100, screen.get_height()//2+50))

        afficherJoueur(screen, police, players, actualPlayer)

        screen.blit(escapeTxt, (10, 10))

        py.display.flip()

        clock.tick(60)
    return players