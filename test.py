import pygame as p
import random 

p.init()
screen = p.display.set_mode((500,800))
clock = p.time.Clock()
running = True
y0 = 400
v0 = 0
t = 1/60
a = 2000
time = 0

gap_width = 70

x_obs = 400
y_gap = 400
y_top = 400 - gap_height/2
y_bottom = 400 + gap_height/2
v_obs = 150
while running:
    for event in p.event.get():
        if event.type == p.QUIT:
            running = False
        elif event.type == p.KEYDOWN:
            if event.key == p.K_SPACE:
                v0 = - 500
            
    screen.fill("blue")
    gap_height = random.randint(100,150)
    
    
    top_rectangle = p.draw.rect(screen, "green", (x_obs-gap_width/2,0, gap_width, y_top))
    bottom_rectangle = p.draw.rect(screen, "green", (x_obs-gap_width/2, y_bottom, gap_width, 800-y_bottom))
    x_obs -= t*v_obs
    
    # RENDER YOUR GAME HERE
    y = y0 + v0*t +a/2*(t**2)
    y0 = y
    v0 = v0 + a*t
    p.draw.circle(screen, "yellow", (100,y), 15)
    
    p.display.flip()
    clock.tick(60)
    time += t
    
p.quit()
