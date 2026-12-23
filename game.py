import numpy as np
import pygame as p
import random
import neural_network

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

class Bird:
    def __init__(self,brain):
        self.y = 400
        self.v = 0
        self.alive = True
        self.score = 0
        self.r = 18
        self.x = 125
        self.brain = brain

    def update(self):
        t = 1/60
        a = 1600
        self.y = self.y + self.v * t + a / 2 * (t ** 2)
        self.v = self.v + a * t
        self.score += 1

    def jump(self):
        self.v = -440

    def draw(self,screen):
        p.draw.circle(screen, "yellow", (self.x, self.y), self.r)
        self.hitbox = p.Rect(125 - self.r, self.y - self.r, 2 * self.r, 2 * self.r)

    def decide(self,next_obs):
        inputs = np.array([self.y / 800, self.v / 800, next_obs.x_obs / 500, next_obs.y_gap / 525])
        if self.brain != None:
            if self.brain.output(inputs):
                self.jump()

    
def main(population,clocktick):
    p.init()
    screen = p.display.set_mode((500,800))
    clock = p.time.Clock()
    running = True
    score = 0
    t = 1/60


    birds = [Bird(brain) for brain in population]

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
                    for bird in birds:
                        if bird.alive and bird.brain == None:
                            bird.jump()
                
        screen.fill("blue")

        #AI control
        for obs in obstacle_list:
            if obs.x_obs + obs.gap_width >= 125 - 18:
                next_obs = obs
                break

        for bird in birds:
            if bird.alive:
                bird.decide(next_obs)


        for obstacle in obstacle_list:
            obstacle.x_obs -= t*v_obs
            obstacle.draw()
        if obstacle_list[0].x_obs <= -obstacle_list[0].gap_width:
            obstacle_list.pop(0)
            new_obs_x = obstacle_list[-1].x_obs + obstacle_distance
            obstacle_list.append(Obstacle(screen, new_obs_x))

        for bird in birds:
            if bird.alive:
                bird.update()
                bird.draw(screen)

                #death conditions
                if obstacle_list[0].top.colliderect(bird.hitbox) or obstacle_list[0].bottom.colliderect(bird.hitbox):
                    bird.alive = False
                if bird.y <= 0 or bird.y >= 800:
                    bird.alive = False
        running = True in [bird.alive for bird in birds]
        p.display.flip()
        clock.tick(clocktick)
        
        
    p.quit()
    return {bird.brain: bird.score for bird in birds}

if __name__ == "__main__":
    population = [neural_network.NeuralNetwork() for _ in range(100)]
    main(population)
    
