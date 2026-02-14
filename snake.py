import pygame
import random
import time
import sys
pygame.init()

WHITE=(255,255,255)
BLACK=(0,0,0)
RED=(255,0,0)
GREEN=(0,255,0)
BLUE=(0,0,255)

WIDTH=600
HEIGHT=400

BLOCK_SIZE=10
SPEED=10

screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("SNAKE GAME!!!")
clock=pygame.time.Clock()
font=pygame.font.SysFont("bahnschrift",40)

def show_score(score):
    value=font.render(f"SCORE:{score}",True,WHITE)
    screen.blit(value,[10,10])

def game_loop():
    game_over=False
    game_close=False
    
    x=WIDTH/2
    y=HEIGHT/2

    dx=0
    dy=0

    snake=[]
    snake_length=1

    food_x=round(random.randrange(0,WIDTH-BLOCK_SIZE)/10.0)*10.0
    food_y=round(random.randrange(0,HEIGHT-BLOCK_SIZE)/10.0)*10.0

    while not game_over:
        while game_close:
            screen.fill(BLACK)
            msg=font.render("GAMEOVER.PRESS Q TO QUIT OR C PLAY AGAIN",True,RED)
            screen.blit(msg,[WIDTH/6,HEIGHT/3])
            show_score(snake_length-1)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type==pygame.KEYDOWN:
                    if event.key==pygame.K_q:
                        game_over=True
                        game_close=False
                    if event.key==pygame.K_c:
                        game_loop()

        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                game_over=True
            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_LEFT:
                    dx=-BLOCK_SIZE
                    dy=0
                elif event.key==pygame.K_RIGHT:
                    dx=BLOCK_SIZE
                    dy=0
                elif event.key==pygame.K_UP:
                    dx=0
                    dy=-BLOCK_SIZE
                elif event.key==pygame.K_DOWN:
                    dx=0
                    dy=BLOCK_SIZE

        x+=dx
        y+=dy

        if x>=WIDTH or x<0 or y>=HEIGHT or y<0:
            game_close=True
        screen.fill(BLACK)
        pygame.draw.rect(screen,GREEN,[food_x,food_y,BLOCK_SIZE,BLOCK_SIZE])
        snake_head=[]
        snake_head.append(x)
        snake_head.append(y)
        snake.append(snake_head)
        if len(snake)>snake_length:
            del snake[0]
        for segment in snake[:-1]:
            if segment==snake_head:
                game_close=True


        for segment in snake:
            pygame.draw.rect(screen,BLUE,[segment[0],segment[1],BLOCK_SIZE,BLOCK_SIZE])
        show_score(snake_length-1)
        pygame.display.update()
        if x==food_x and y==food_y:
            food_x=round(random.randrange(0,WIDTH-BLOCK_SIZE)/10.0)*10.0
            food_y=round(random.randrange(0,HEIGHT-BLOCK_SIZE)/10.0)*10.0
            snake_length+=1
        clock.tick(SPEED)
    pygame.quit()
    quit()
game_loop()

                
