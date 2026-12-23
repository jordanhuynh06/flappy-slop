import pygame as p
import random

class Obstacle: 
    def __init__(self, screen, x_obs):
        self.screen = screen
        self.x_obs = x_obs
        self.y_gap = random.randint(120,525)
        self.gap_height = 155
        self.gap_width = 80
        
    def draw(self):
        y_top = self.y_gap
        y_bottom = self.y_gap + self.gap_height
            
        p.draw.rect(self.screen, "green", (self.x_obs, 0, self.gap_width, y_top))
        p.draw.rect(self.screen, "green", (self.x_obs, y_bottom, self.gap_width, 800-y_bottom))
        
        self.top = p.Rect(self.x_obs, 0, self.gap_width, y_top)
        self.bottom = p.Rect(self.x_obs, y_bottom, self.gap_width, 800-y_bottom)
    
def main():
    p.init()
    screen = p.display.set_mode((500,800))
    clock = p.time.Clock()
    running = True
    score = 0
    y0 = 400
    v0 = 0
    t = 1/60
    a = 1600
    time = 0



    v_obs = 220
    obstacle_distance = 300
    
    obstacle_list = []
    for i in range(3):
        obstacle = Obstacle(screen, 500 + obstacle_distance * i)
        obstacle_list.append(obstacle)
        obstacle.draw()
        
    while running:
        for event in p.event.get():
            if event.type == p.QUIT:
                running = False
            elif event.type == p.KEYDOWN:
                if event.key == p.K_SPACE:
                    v0 = -440
                
        screen.fill("blue")
        
        for obstacle in obstacle_list:
            obstacle.x_obs -= t*v_obs
            obstacle.draw()
        if obstacle_list[0].x_obs <= -obstacle_list[0].gap_width:
            obstacle_list.pop(0)
            score += 1
            new_obs_x = obstacle_list[-1].x_obs + obstacle_distance
            obstacle_list.append(Obstacle(screen, new_obs_x))
            

        
        y = y0 + v0*t +a/2*(t**2)
        y0 = y
        v0 = v0 + a*t
        r = 18
        p.draw.circle(screen, "yellow", (125,y), r)
        bird = p.Rect(125-r,y-r, 2*r, 2*r)
        
        #death conditions
        if obstacle_list[0].top.colliderect(bird) or obstacle_list[0].bottom.colliderect(bird):
            running = False
        if bird.top <= -r or bird.bottom >= 800:
            running = False
            
        
        p.display.flip()
        clock.tick(60)
        
        
    p.quit()
    print(score)

if __name__ == "__main__":
    main()
    
