import pygame as py
import random

import game
import menu
import chating

py.init()

# variable init pygame
flags = py.FULLSCREEN

screen = py.display.set_mode((500, 500))
clock = py.time.Clock()
py.font.init

# variable jeu

players = [["POLO", 0], ["MOI", 0]]
nbrBatonnets = 20  

policePressStart = py.font.Font("PressStart2P-Regular.ttf", 26)
policeGame = py.font.Font("PressStart2P-Regular.ttf", 10)
policeChating = py.font.Font("PressStart2P-Regular.ttf", 10)

py.mixer.music.load("fort_boyard.ogg")
py.mixer.music.play()

logoFortBoyard = py.image.load("fort-boyard-logo.png")

welcomeText = ["welcome to the last fort Boyard challenge", "THE STICK GAME", "the rules ares simples :", "select 1, 2 or 3 sticks (with the arrows)", "the player who play have a red point", "and don\'t take the last one", "NOW PLAY !!!"]

# structure jeu

def main(players, nbrBatonnets):
    menu.menu(screen, clock, policePressStart, logoFortBoyard)
    chating.chating(screen, clock, policeChating, welcomeText)
    while True:
        game.game(screen, clock, nbrBatonnets, policeGame, players)

        random.shuffle(players)
        nbrBatonnets = random.randint(10, 20)




# lancement fonction main

main(players, nbrBatonnets)

# desinitialisation de pygame

py.font.quit()
py.quit()