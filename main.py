import pygame
from classes import BoomBall, FoodBall, PlayerBall
import random
from settings import SCREEN_WIDTH, SCREEN_HEIGHT, GAME_TITLE, GAME_TICK_RATE

class Game:
    def __init__(self) -> None:
        random.seed(42)  # 设置随机种子以获得可重复的结果
        pygame.init()  # 初始化 Pygame

        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))  # 创建一个窗口，大小为 1280x960
        pygame.display.set_caption(GAME_TITLE)  # 设置窗口标题
        self.clock = pygame.time.Clock()  # 创建一个时钟对象，用于控制游戏帧率
        self.running = True  # 游戏主循环标志

        self.player_balls = pygame.sprite.Group()
        self.player_balls.add(PlayerBall(640, 480, 2000, PlayerBall.get_random_color()))  # 创建一个玩家球体，初始位置在屏幕中心，质量为 200

        """创建食物球体"""
        self.foodballs = pygame.sprite.Group()
        for _ in range(100):
            x = random.randint(20, SCREEN_WIDTH - 20)
            y = random.randint(20, SCREEN_HEIGHT - 20)
            mass = random.randint(10, 100)
            self.foodballs.add(FoodBall(x, y, mass))
        
        """创建炸弹球体"""
        self.boomballs = pygame.sprite.Group()
        for _ in range(20):
            x = random.randint(20, SCREEN_WIDTH - 20)
            y = random.randint(20, SCREEN_HEIGHT - 20)
            self.boomballs.add(BoomBall(x, y))
    def run(self):
        while self.running:

            """处理事件"""
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
            
            """移动玩家球体"""
            for player_ball in self.player_balls:
                player_ball.move()
            
            for player_ball, foodballs in pygame.sprite.groupcollide(self.player_balls, self.foodballs, False, False, collided=PlayerBall.collide_food).items():
                for foodball in foodballs:
                    player_ball.eat(foodball)
                    foodball.kill()  # 从食物球体组中移除被吃掉的食物球体
                    self.foodballs.add(FoodBall(random.randint(20, SCREEN_WIDTH - 20), random.randint(20, SCREEN_HEIGHT - 20), random.randint(10, 500)))  # 添加一个新的食物球体
            
            for player_ball, boomballs in pygame.sprite.groupcollide(self.player_balls, self.boomballs, False, False, collided=PlayerBall.collide_boom).items():
                pieces_balls = []
                for boomball in boomballs:
                    pieces_balls = player_ball.eat_boom(boomball)
                    boomball.kill()  # 从炸弹球体组中移除被吃掉的炸弹球体
                    player_ball.kill()  # 从玩家球体组中移除被吃掉的玩家球体
                    break  # 只处理一次碰撞，避免一个玩家球体同时吃掉多个炸弹球体
                for pieces_ball in pieces_balls:
                    self.player_balls.add(pieces_ball)  # 将炸弹爆炸后产生的碎片球体添加到玩家球体组中
                break  # 只处理一次碰撞，避免一个玩家球体同时吃掉多个炸弹球体
            
            flag_intergrate_dict = []
            for player_ball1, player_balls in pygame.sprite.groupcollide(self.player_balls, self.player_balls, False, False, collided=PlayerBall.collide).items():
                for player_ball2 in player_balls:
                    if player_ball1 in flag_intergrate_dict:
                        continue  # 如果 player_ball1 已经融合过了，就跳过这个循环
                    if player_ball1 != player_ball2:  # 确保不与自己碰撞
                        player_ball1.intergrate(player_ball2)  # 融合两个玩家球体，增加质量
                        flag_intergrate_dict.append(player_ball2)  # 标记已经融合过的玩家球体
                        player_ball2.kill()  # 从玩家球体组中移除被融合的玩家球体

            """填充背景颜色"""
            self.screen.fill("purple")

            """绘制玩家球体和食物球体"""
            for foodball in self.foodballs:
                foodball.draw(self.screen)

            for boomball in self.boomballs:
                boomball.draw(self.screen)

            for player_ball in self.player_balls:
                player_ball.draw(self.screen)
            
            """更新屏幕显示"""
            pygame.display.flip()

            

            self.clock.tick(GAME_TICK_RATE)

        pygame.quit()

def main():
    game = Game()
    game.run()
    

if __name__ == "__main__":
    main()