

import pygame
import random

class RainOfCoins:
    def __init__(self):
        pygame.init()
    
        self.window_width = 640
        self.window_height = 480
        self.window = pygame.display.set_mode((self.window_width, self.window_height))
        pygame.display.set_caption("Rain of Coins")

        self.player = pygame.image.load("robot.png")
        self.coin = pygame.image.load("coin.png")
        self.monster = pygame.image.load("monster.png")
        self.player_x = self.window_width / 2 - self.player.get_width()
        self.player_y = self.window_height - self.player.get_height()
        self.to_left = False
        self.to_right = False
        self.counter = 0
        self.lives = 3
        self.game_font = pygame.font.SysFont("Arial", 24)
        self.start = True

        self.create_coins()
        self.create_monsters()
        self.clock = pygame.time.Clock()
        self.main_loop()

    def main_loop(self):
        while True:
            if self.start:
                self.start_screen()
            if self.lives <= 0:
                self.show_game_over()
                continue
            if self.counter == 20:
                self.won_game()
                continue
            self.check_events()
            self.coin_moves()
            self.monster_moves()
            self.draw_window()
            self.clock.tick(60)
    
    def create_coins(self):
            self.coin_num = 10
            self.coins = []
            for coin in range(self.coin_num):
                while True:
                    new_x = random.randint(0,640 - self.coin.get_width())
                    new_y = -random.randint(100, 700)
                    new_rect = pygame.Rect(new_x, new_y, self.coin.get_width(), self.coin.get_height())

                    overlap = False
                    for coin in self.coins:
                        coin_rect = pygame.Rect(coin[0], coin[1], self.coin.get_width(), self.coin.get_height())
                        if new_rect.colliderect(coin_rect):
                            overlap = True
                            break
                    if overlap == False:
                        self.coins.append([new_x, new_y])
                        break
    
    def create_monsters(self):
            self.monster_num = 6
            self.monsters = []
            for monster in range(self.monster_num):
                while True:
                    new_x = random.randint(0,640 - self.monster.get_width())
                    new_y = -random.randint(100, 700)
                    new_rect = pygame.Rect(new_x, new_y, self.monster.get_width(), self.monster.get_height())

                    overlap = False
                    for monster in self.monsters:
                        monster_rect = pygame.Rect(monster[0], monster[1], self.monster.get_width(), self.monster.get_height())
                        if new_rect.colliderect(monster_rect):
                            overlap = True
                            break
                    if overlap == False:
                        self.monsters.append([new_x, new_y])
                        break

    def check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    self.to_left = True
                if event.key == pygame.K_RIGHT:
                    self.to_right = True
            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT:
                    self.to_left = False
                if event.key == pygame.K_RIGHT:
                    self.to_right = False
            if event.type == pygame.QUIT:
                exit()
        # Collision with coin detection
        player_rect = self.player.get_rect(topleft=(self.player_x, self.player_y))
        for coin in self.coins:
            coin_rect = self.coin.get_rect(topleft=(coin[0],coin[1]))
            if player_rect.colliderect(coin_rect):
                self.counter += 1
                coin[0] = random.randint(0, 640 - self.coin.get_width())
                coin[1] = -random.randint(100, 700)
        # Collision with monster detection
        for monster in self.monsters:
            monster_rect = self.monster.get_rect(topleft=(monster[0],monster[1]))
            if player_rect.colliderect(monster_rect):
                self.lives -= 1
                monster[0] = random.randint(0, 640 - self.monster.get_width())
                monster[1] = -random.randint(100, 700)

        if self.to_left:
            if self.player_x > 0:
                self.player_x -= 2
        if self.to_right:
            if self.player_x + self.player.get_width() < 640:
                self.player_x += 2
        
    
    def coin_moves(self):
        for i in range(self.coin_num):
            if self.coins[i][1] <= 480:
                self.coins[i][1] += 2
            else:
                while True:
                    new_x = random.randint(0,640 - self.coin.get_width())
                    new_y = -random.randint(100, 700)
                    new_rect = pygame.Rect(new_x, new_y, self.coin.get_width(), self.coin.get_height())
                    overlap = False
                    for j in range(self.coin_num):
                        if i == j: # same coin
                            continue
                        other_rect = pygame.Rect(self.coins[j][0], self.coins[j][1], self.coin.get_width(), self.coin.get_height())
                        if new_rect.colliderect(other_rect):
                            overlap = True
                            break
                    if overlap == False:
                        self.coins[i][0] = new_x
                        self.coins[i][1] = new_y
                        break
    
    def monster_moves(self):
        for i in range(self.monster_num):
            if self.monsters[i][1] <= 480:
                self.monsters[i][1] += 3
            else:
                while True:
                    new_x = random.randint(0,640 - self.monster.get_width())
                    new_y = -random.randint(100, 700)
                    new_rect = pygame.Rect(new_x, new_y, self.monster.get_width(), self.monster.get_height())
                    overlap = False
                    for j in range(self.monster_num):
                        if i == j: # same coin
                            continue
                        other_rect = pygame.Rect(self.monsters[j][0], self.monsters[j][1], self.monster.get_width(), self.monster.get_height())
                        if new_rect.colliderect(other_rect):
                            overlap = True
                            break
                    if overlap == False:
                        self.monsters[i][0] = new_x
                        self.monsters[i][1] = new_y
                        break
    
    def start_screen(self):
        self.window.fill((25,250,250))
        start_font = pygame.font.SysFont("Arial", 30)
        start_text = start_font.render("Press space to start!", True, (0,0,0))
        guide = start_font.render("Collect 20 coins to win!", True, (0,0,0))
        self.window.blit(start_text, (175, 400))
        self.window.blit(guide, (150,200))
        pygame.display.flip()
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        waiting = False
                        self.start = False

    def show_game_over(self):
        self.window.fill((0,0,0))
        font = pygame.font.SysFont("Arial", 60)
        smaller_font = pygame.font.SysFont("Arial", 24)
        game_over_text = font.render("Game Over!", True, (255,0,0))
        restart_text = smaller_font.render("Press r to restart or q to quit", True, (255,0,0))
        self.window.blit(game_over_text, (150, 175))
        self.window.blit(restart_text, (175, 350))
        pygame.display.flip()
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        self.reset_game()
                        waiting = False
                    elif event.key == pygame.K_q:
                        pygame.quit()
                        exit()
    
    def reset_game(self):
        self.lives = 3
        self.counter = 0
        self.player_x = 640 / 2 - self.player.get_width()
        self.player_y = 480 - self.player.get_height()
        self.to_left = False
        self.to_right = False
        for i in range(self.coin_num):
            self.coins[i][0] = random.randint(0,640 - self.coin.get_width())
            self.coins[i][1] = -random.randint(100, 700)
        for i in range(self.monster_num):
            self.monsters[i][0] = random.randint(0,640 - self.monster.get_width())
            self.monsters[i][1] = -random.randint(100, 700)
    
    def won_game(self):
        self.window.fill((0,250,0))
        font = pygame.font.SysFont("Arial", 60)
        smaller_font = pygame.font.SysFont("Arial", 24)
        won_text = font.render("Congrats, you won!", True, (0,0,0))
        restart_text = smaller_font.render("Press r to restart or q to quit", True, (0,0,0))
        self.window.blit(won_text, (90, 175))
        self.window.blit(restart_text, (175, 350))
        pygame.display.flip()
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        self.reset_game()
                        waiting = False
                    elif event.key == pygame.K_q:
                        pygame.quit()
                        exit()

    def draw_window(self):
        self.window.fill((250, 250, 250))
        self.window.blit(self.player, (self.player_x, self.player_y))
        for i in range(self.coin_num):
            self.window.blit(self.coin, (self.coins[i][0], self.coins[i][1]))
        for i in range(self.monster_num):
            self.window.blit(self.monster, (self.monsters[i][0], self.monsters[i][1]))
        text = self.game_font.render(f"Points: {self.counter}", True, (0, 0, 0))
        lives = self.game_font.render(f"Lives: {self.lives}", True, (0,0,0))
        self.window.blit(text, (520, 20))
        self.window.blit(lives, (20, 20))
        pygame.display.flip()


if __name__ == "__main__":
    RainOfCoins()