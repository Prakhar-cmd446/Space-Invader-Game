import pygame
import random
from pygame import mixer
import math
#for initialize the game window
pygame.init()

#create the screen of the game
screen=pygame.display.set_mode((800,600))
pygame.display.set_caption('Space Game')

#for sound
mixer.music.load('./images/background.wav')
mixer.music.play(-1)


#for background
background=pygame.image.load("./images/background.png")


#for setting the icon of game
#icon=pygame.image.load(".//images//ufo.png")
#pygame.display.set_icon(icon)


#to set the player image
playerimg=pygame.image.load('./images/player.png')
playerX=370
playerY=480

player_change=0


def player():
    screen.blit(playerimg,(playerX,playerY))

#for enemy
enemyImg=[]
enemyX=[]
enemyY=[]
enemyX_change=[]
enemyY_change=[]
no_of_enemies=6
for i in range(no_of_enemies):
    enemyImg.append(pygame.image.load('./images/enemy.png'))
    enemyX.append(random.randint(0,736))
    enemyY.append(random.randint(50, 150))
    enemyX_change.append(4)
    enemyY_change.append(40)
def enemy(x,y,i):
    screen.blit(enemyImg[i],(x,y))

#for bullet
bulletImg=pygame.image.load('./images/bullet.png')
bulletX=0
bulletY=480
bllletX_change=0
bulletY_change=20
bullet_state='ready'

def fire_bullet(x,y):
    global bullet_state
    bullet_state='fire'
    screen.blit(bulletImg,(x+16,y+10))

#score
score_value=0
font=pygame.font.Font('freesansbold.ttf',32)

textX=10
textY=10

#gameover
over_font=pygame.font.Font('freesansbold.ttf',64)

def show_score(x,y):
    score=font.render("Score"+str(score_value),True,(255,255,255))
    screen.blit(score,(x,y))

def game_over_text():
    over_text=over_font.render('Game Over',True,(255,255,255))
    screen.blit(over_text,(200,500))

def isCollission(enemyX,enemyY,bulletX,bulletY):
    distance=math.sqrt(math.pow(enemyX-bulletX,2)+(math.pow(enemyY-bulletY,2)))

    if distance<27:
        return True
    else:
        return False
running=True
while running:
    screen.fill((0,0,0))
    screen.blit(background,(0,0))
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_LEFT:
                player_change=-3
            elif event.key==pygame.K_RIGHT:
                player_change=3
            elif event.key==pygame.K_SPACE:
                if bullet_state=='ready':
                    bulletSound=mixer.Sound('./images/explosion.wav')
                    bulletSound.play()
                    bulletX=playerX
                    fire_bullet(bulletX,bulletY)
        if event.type==pygame.KEYUP:
            if event.key==pygame.K_LEFT or event.key==pygame.K_RIGHT:
                player_change=0
    #for fill the background color

    if playerX<=0:
        playerX=0
    if playerX>=740:
        playerX=740
    playerX+=player_change
    player()

    for i in range(no_of_enemies):
        #game over
        if enemyY[i]>440:
            for j in range(no_of_enemies):
                enemyY[j]=2000
            game_over_text()
            break
        enemyX[i]+=enemyX_change[i]
        if enemyX[i]<=0:

            enemyY[i]+=enemyY_change[i]
            enemyX_change[i]=3
        if enemyX[i] >= 740:
            enemyX_change[i] = -3
            enemyY[i]+=enemyY_change[i]
        collision=isCollission(enemyX[i],enemyY[i],bulletX,bulletY)
        if collision:
            explosionSound=mixer.Sound('./images/explosion.wav')
            explosionSound.play()
            bulletY=480
            bullet_state='ready'
            score_value+=1
            enemyX[i]=random.randint(0,736)
            enemyY[i] = random.randint(50, 150)

        enemy(enemyX[i],enemyY[i],i)
    if bulletY<=0:
        bulletY=480
        bullet_state='ready'
    if bullet_state=='fire':
        fire_bullet(bulletX,bulletY)
        bulletY-=bulletY_change
    pygame.display.update()

