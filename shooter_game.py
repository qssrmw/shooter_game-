#Создай собственный Шутер!

from time import time as timer
from pygame import *
from random import *

window = display.set_mode((700, 500))
display.set_caption('Шутер')

background = transform.scale(image.load('galaxy.jpg'), (700, 500))

win_width = 700
win_height = 500

font.init()
font2 = font.Font(None, 36)
font1 = font.SysFont("Arial",36)
win = font1.render("Игра окончена! Вы выиграли!", True,(255,255,255))
lose = font1.render("Игра окончена! Вы проиграли!",True,(180,0,0))

mixer.init()
mixer.music.load('space.ogg') 
mixer.music.play()
fire = mixer.Sound('fire.ogg')

FPS = 60

lost = 0
score = 0
lives = 3

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed, size_x, size_y):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 0:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - self.rect.width:
            self.rect.x += self.speed
    def Fire(self):
        #global bullets_fired, reload_time
            bullet = Bullet('bullet.png', self.rect.centerx, self.rect.top, -5, 25, 25)
            bullets.add(bullet)
class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lost
        if self.rect.y > win_height:
            self.rect.x = randint(80, 620)
            self.rect.y = 0
            lost += 1

class Bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.bottom < 0:
            self.kill()

class Meteor(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y > win_height:
            self.rect.x = randint(80, 620)
            self.rect.y = 0

enemies = sprite.Group()
bullets = sprite.Group()
meteors = sprite.Group()

player = Player('rocket.png', 350, 400, 5, 65, 65)

for i in range(5):
    enemy = Enemy('ufo.png', randint(100, 400), 0, randint(1, 3), 65, 65)
    enemies.add(enemy)

for i in range(3):
    meteor = Meteor('asteroid.png', randint(80, 620), 0, randint(1, 3), 65, 65)
    meteors.add(meteor)

finish = False
game = True
clock = time.Clock()

rel_time = False
num_fire = 0

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                if num_fire < 5 and rel_time == False:
                    num_fire = num_fire + 1
                    fire.play()
                    player.Fire()
                if num_fire >= 5 and rel_time == False: 
                    last_time = timer()
                    rel_time = True

    if not finish:
        
        window.blit(background, (0, 0))

        player.update()
        enemies.update()
        bullets.update()
        meteors.update()

        player.reset()
        enemies.draw(window)
        bullets.draw(window)
        meteors.draw(window)

        if rel_time == True:
            now_time = timer()
            if now_time - last_time < 3:
                reload = font2.render("Wait, reload...", 1,(150,0,0))
                window.blit(reload,(260,460))
            else:
                num_fire = 0  
                rel_time = False

        collides = sprite.groupcollide(bullets, enemies, True, True)
        for i in collides:
            score += 1
            enemy = Enemy('ufo.png', randint(100, 400), 0, randint(1, 3), 65, 65)
            enemies.add(enemy)
        
        if sprite.spritecollide(player,enemies,True) or sprite.spritecollide(player,meteors,True):
            lives -= 1
            if lives <= 0:
                window.blit(lose, (100, 250))
                finish = True

        if score >= 10:
            window.blit(win, (100, 250))
            finish = True

        if lost >= 3 or lives <= 0:
            window.blit(lose, (100, 250))
            finish = True

        score_text_missed = font2.render('Пропущено: ' + str(lost), 1, (255, 255, 255))
        score_text_killed = font2.render('Счет: ' + str(score), 1, (255, 255, 255))
        lives_text = font2.render('Жизни: ' + str(lives), 1, (255, 255, 255))

        window.blit(score_text_missed, (10,50))
        window.blit(score_text_killed, (10,10))
        window.blit(lives_text, (550,30))

        display.update()

    clock.tick(FPS)



