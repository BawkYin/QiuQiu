import pygame
from classes import FoodBall, PlayerBall
import random

def main():
    random.seed(42)  # 设置随机种子以获得可重复的结果
    pygame.init()  # 初始化 Pygame
    screen = pygame.display.set_mode((1280, 960))  # 创建一个窗口，大小为 1280x960
    pygame.display.set_caption("Ball Game")  # 设置窗口标题
    clock = pygame.time.Clock()  # 创建一个时钟对象，用于控制游戏帧率
    running = True  # 游戏主循环标志

    player_balls = [PlayerBall(640, 480, 200)]  # 创建一个玩家球体，初始位置在屏幕中心，质量为 200

    foodballs = []
    for _ in range(100):
        x = random.randint(20, 1200)
        y = random.randint(20, 900)
        mass = random.randint(10, 50)
        foodballs.append(FoodBall(x, y, mass))

    while running:

        """处理事件"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        """填充背景颜色"""
        screen.fill("purple")

        """绘制玩家球体和食物球体"""
        for player_ball in player_balls:
            player_ball.draw(screen)

        for foodball in foodballs:
            foodball.draw(screen)
        
        """更新屏幕显示"""
        pygame.display.flip()

        for player_ball in player_balls:
            player_ball.move()

        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()