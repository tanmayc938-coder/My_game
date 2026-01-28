import pygame as p  
#import numpy as np
import random
import math
from pygame import mixer
p.init()
#sound
mixer.music.load("op.mp3")
mixer.music.play(-1)
#size
so = p.display.set_mode((1600,900))
#backgroud
bg = p.image.load("fight.png")
#icon and title
cap = p.display.set_caption("Tanmay bhoi ki game")
icon = p.image.load('tan.png')
p.display.set_icon(icon)
# multiple player
play2 = []
playx1 = []
playy2 = []
playx1_change = []
playy2_change =[]
number = 30
for i in range(number):
    #player2
    play2.append(p.image.load("rahul.png"))
    playx1.append(random.randint(0,1590))
    playy2.append(random.randint(50,900))
    playx1_change.append(7)
    playy2_change.append(7)
#font
score = 0
style = p.font.Font("Minecraft.ttf",60)
textx = 10
texty = 10
def scoree(x,y):
    scory = style.render("score:"+ str(score),True,(0, 90, 119))
    so.blit(scory,(x,y))
 # game over text
fant = p.font.Font("Minecraft.ttf",60)
tetx = 400
tety = 500
def geme():
    sen = fant.render("Game Over :(",True,(0,0,0))
    so.blit(sen,(498,454))
#player1
play = p.image.load("modi.png")
playx = 360
playy = 480
playx_change = 0
playy_change = 0
#baby oil
baby = p.image.load("wep.png")
babyx = 360
babyy = 480
babyx_change = 0 
babyy_change = 10
baby_state = "calm"
def player(x,y):
    so.blit(play,(playx,playy))
def shoot_baby(x,y):
    global baby_state
    baby_state = "crying"
    so.blit(baby,(x + 16,y + 10))
def playe(x,y,i):
    so.blit(play2[i],(x,y))
def collide(playx1,playy2,babyx,babyy):
    distance = math.sqrt((math.pow(playx1-babyx,2))+(math.pow(playy2-babyy,2)))
    if distance < 27:
        return True
    else:
        return False
def game_over(playx,playy,playx1,playy2):
    displacement = math.sqrt((math.pow(playx - playx1,2))+(math.pow(playy - playy2,2)))
    if displacement < 27:
        return True
    else:
        return False
#window
run = True
while run:
    for event in p.event.get():
        if event.type== p.QUIT:
            run = False
        if event.type == p.KEYDOWN:
            if event.key == p.K_d:
                playx_change = 4
            if event.key == p.K_SPACE:
                if baby_state == 'calm':
                    babyx = playx
                    babyy = playy
                    shoot_baby( babyx,babyy)
            if event.key == p.K_a:
                playx_change = -4
            if event.key == p.K_w:
               playy_change = -4
            if event.key == p.K_s:
                playy_change = 4
        if event.type == p.KEYUP:
            if event.key == p.K_a or event.key == p.K_d:
                playx_change = 0
                #print("stop")
        if event.type == p.KEYUP:
            if event.key == event.key == p.K_w or  event.key == p.K_s:
                 playy_change = 0

        
    so.fill((255,255,255))
    so.blit(bg,(0,0))
    #playy -= 0.1
    #print(playy)
    playx += playx_change
    playy += playy_change
    if playx<=0:
        playx_change = 0
    elif playx>=1316:
        playx_change = 0
    if playy<=0:
        playy_change = 0
    elif playy>=800:
        playy_change = 0
#player 2
    for i in range(number):
        playx1[i] += playx1_change[i]
        playy2[i] += playy2_change[i]
        if playx1[i]<=0:
            playx1_change[i] = 7
        elif playx1[i]>=1316:
            playx1_change[i] = -7
        if playy2[i]<=0:
            playy2_change[i] = 7
        elif playy2[i]>=536:
            playy2_change[i] = -7
    #colide
        collision = collide(playx1[i],playy2[i],babyx,babyy)
        if collision:
            playx1[i] = random.randint(0,1316)
            playy2[i] = random.randint(20,800)
            babyy = 480
            baby_state = "calm"
            score += 1
            print(score)
        playe(playx1[i],playy2[i],i)
        game = game_over(playx,playy,playx1[i],playy2[i])
        is_game_over = False
        if game:
            #for j in range(number):
                #playy2 [j] = 2000
                is_game_over = True
        if not is_game_over:
            (playx1,babyx)
        else:
            geme()
    #shoot_baby(playx,babyy) 
    if babyy<0:
        babyy =480
        baby_state = "calm"
    elif babyx>1000:
        babyx = 360
        baby_state = "calm"
    if baby_state is "crying":
        shoot_baby( babyx,babyy)
        babyy -= babyy_change
        babyx -=  babyx_change
    scoree(textx,texty)
    player(playx,playy)
    p.display.update()