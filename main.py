import pygame
from classes import FoodBall, PlayerBall
import random


class Game:
    def __init__(self) -> None:
        random.seed(42)  # 设置随机种子以获得可重复的结果
        pygame.init()  # 初始化 Pygame

        self.screen = pygame.display.set_mode((1280, 960))  # 创建一个窗口，大小为 1280x960
        pygame.display.set_caption("Ball Game")  # 设置窗口标题
        self.clock = pygame.time.Clock()  # 创建一个时钟对象，用于控制游戏帧率
        self.running = True  # 游戏主循环标志

        self.player_balls = [PlayerBall(640, 480, 200)]  # 创建一个玩家球体，初始位置在屏幕中心，质量为 200

        self.foodballs = []
        for _ in range(100):
            x = random.randint(20, 1200)
            y = random.randint(20, 900)
            mass = random.randint(10, 50)
            self.foodballs.append(FoodBall(x, y, mass))
    
    def run(self):
        while self.running:

            """处理事件"""
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
            
            """移动玩家球体"""
            for player_ball in self.player_balls:
                player_ball.move()
            
            

            """填充背景颜色"""
            self.screen.fill("purple")

            """绘制玩家球体和食物球体"""
            for player_ball in self.player_balls:
                player_ball.draw(self.screen)

            for foodball in self.foodballs:
                foodball.draw(self.screen)
            
            """更新屏幕显示"""
            pygame.display.flip()

            

            self.clock.tick(60)

        pygame.quit()


def main():
    game = Game()
    game.run()
    

if __name__ == "__main__":
    main()