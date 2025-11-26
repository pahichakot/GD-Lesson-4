#This game makes you click on an alien to kill it
import pgzrun
from random import randint

#Dimensions
WIDTH = 400
HEIGHT = 500

TITLE = "Alien"

#Actor in pygame = Sprite in Scratch

#Get actor
alien = Actor("alien")

#Position actor
alien.pos = 50,50

#Intro
message = "Game Starts..."

#VERY IMPORTANT
#Draw actor on screen
def draw():
    screen.clear()
    screen.fill("light blue")
    alien.draw()
    #Print intro message
    screen.draw.text(message,center=(200,20),fontsize = 30, color = "black")

#Alien move to different places
def place():
    alien.x = randint(0,350)
    alien.y = randint(0,450)

#on_mouse_down - in built function which gets triggered when you click on the game screen
def on_mouse_down(pos):
    global message
    #If alien and mouse collide
    if alien.collidepoint(pos):
        message = "Good Shot ! You got it !"
        place()
    else:
        message = "You missed . Try again !"

place()
pgzrun.go()