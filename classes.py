import math
import random
import pygame
from settings import SCREEN_WIDTH, SCREEN_HEIGHT, GAME_TICK_RATE

class BaseBall(pygame.sprite.WeakSprite):
    def __init__(self, x, y, mass, color):
        super().__init__()
        # 中心坐标
        self._x: float = x
        self._y: float = y

        # 质量和密度
        self.mass: float = mass
        self.density: float = 1
        
        # 颜色
        self.color: tuple = color

    @property
    def x(self) -> float:
        return self._x
    
    @x.setter
    def x(self, value: float):
        self._x = max(0, min(SCREEN_WIDTH - 1, value))  # 限制 x 坐标在 0 到 1279 之间
    
    @property
    def y(self) -> float:
        return self._y
    @y.setter
    def y(self, value: float):
        self._y = max(0, min(SCREEN_HEIGHT - 1, value))  # 限制 y 坐标在 0 到 959 之间

    @property
    def radius(self) -> float:
        """根据质量和密度计算半径"""
        return (self.mass / self.density) ** 0.5
    
    @property
    def rect(self) -> pygame.Rect:
        """返回球体的矩形区域，用于碰撞检测"""
        return pygame.Rect(self.x - math.sqrt(2) * self.radius / 2, self.y - math.sqrt(2) * self.radius / 2, math.sqrt(2) * self.radius, math.sqrt(2) * self.radius)

    def draw(self, screen):
        """在屏幕上绘制球体"""
        pygame.draw.circle(screen, self.color, (self.x, self.y),  self.radius)
    


class PlayerBall(BaseBall):
    def __init__(self, x, y, mass, color):
        super().__init__(x, y, mass, color)
        self.energy = GAME_TICK_RATE / 10 * 100  # 初始能量，单位为每秒消耗的能量

    @property
    def    base_speed(self) -> float:
        return 30.0

    @property
    def speed(self) -> float:
        """根据质量计算球体的速度"""
        speed =  self.base_speed / (self.mass ** 0.5)
        return min(max(speed, 1), 50)  # 限制速度在 1 到 50 之间
    def move(self):
        """移动球体"""
        if not pygame.mouse.get_focused():  # 只有当鼠标在窗口内时才移动
                return

        mouse_x, mouse_y = pygame.mouse.get_pos()
        dx = mouse_x - self.x
        dy = mouse_y - self.y
        distance = (dx ** 2 + dy ** 2) ** 0.5

        if distance <= self.radius / 2:  # 只有当鼠标位置与球体中心的距离大于球体半径的一半时才移动
            return
        
        speed = self.speed
        if pygame.mouse.get_pressed()[0]:
            if self.energy > 0:
                speed *= 3 # 鼠标左键按下时速度增加 200%
                self.energy -= 10  # 消耗能量
        else:
            self.energy = min(self.energy + 1, GAME_TICK_RATE * 100)  # 鼠标左键未按下时恢复能量
            

        self.x += (speed * dx / distance)
        self.y += (speed * dy / distance)

    @staticmethod
    def get_random_color() -> tuple:
        return (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
    
    
    def eat(self, foodball: FoodBall):
        """吃掉食物球体，增加质量"""
        self.mass += foodball.mass
    
    def eat_boom(self, boomball: BoomBall):
        pieces = random.randint(5, 8)  # 随机生成炸弹爆炸后产生的碎片数量
        pieces_balls = []
        total_mass = self.mass + boomball.mass
        sum_mass = 0
        for _ in range(pieces-1):
            angle = random.uniform(0, 2 * math.pi)  # 随机生成碎片的发散角度
            speed = random.uniform(100, 300)  # 随机生成碎片的速度
            while True:
                mass = random.uniform(total_mass * 1  / pieces / 2, total_mass * 1  / pieces)
                if sum_mass + mass < total_mass:
                    break
            sum_mass += mass
            pieces_balls.append(PlayerBall(self.x + speed * math.cos(angle), self.y + speed * math.sin(angle), mass, self.color))  # 创建碎片球体，并将其添加到列表中
        angle = random.uniform(0, 2 * math.pi)
        speed = random.uniform(10, 50)
        pieces_balls.append(PlayerBall(self.x, self.y, total_mass - sum_mass, self.color))  # 创建最后一个碎片球体，质量为剩余的质量
        return pieces_balls
    
    def intergrate(self, other: PlayerBall):
        """与另一个玩家球体融合，增加质量"""
        self.mass += other.mass
    
    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (self.x, self.y),  self.radius)
        
        pygame.draw.rect(screen, (255, 255, 255), (self.x - self.radius, self.y + self.radius / 2, self.radius * 2, self.radius / 4))  # 绘制能量条背景
        energy_width = self.radius * 2 * (self.energy / (GAME_TICK_RATE / 10 * 100))
        pygame.draw.rect(screen, (0, 255, 0), (self.x - self.radius, self.y + self.radius / 2, energy_width, self.radius / 4))  # 绘制能量条

    @staticmethod
    def collide(player_ball1: PlayerBall, player_ball2: PlayerBall) -> bool:
        """判断两个玩家球体是否碰撞"""
        distancesquared = ((player_ball1.x - player_ball2.x) ** 2 + (player_ball1.y - player_ball2.y) ** 2)
        return distancesquared < 0.01 * (player_ball1.radius + player_ball2.radius) ** 2
            


    @staticmethod
    def collide_food(player_ball: PlayerBall, foodball: FoodBall) -> bool:
        """判断玩家球体和食物球体是否碰撞"""
        distancesquared = ((player_ball.x - foodball.x) ** 2 + (player_ball.y - foodball.y) ** 2)
        return distancesquared < 0.5 * (player_ball.radius + foodball.radius) ** 2
    
    @staticmethod
    def collide_boom(player_ball: PlayerBall, boomball: BoomBall) -> bool:
        """判断玩家球体和炸弹球体是否碰撞"""
        if player_ball.mass < boomball.mass:
            return False  # 只有当玩家球体的质量大于炸弹球体的质量时才发生碰撞
        distancesquared = ((player_ball.x - boomball.x) ** 2 + (player_ball.y - boomball.y) ** 2)
        return distancesquared < 1 * (player_ball.radius + boomball.radius) ** 2


class FoodBall(BaseBall):
    """食物球体，玩家可以吃掉它们来增加质量"""
    def __init__(self, x, y, mass):
        super().__init__(x, y, mass, self.get_random_color())

    def get_random_color(self) -> tuple:
        return (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))


class BoomBall(BaseBall):
    """炸弹球体，碰撞后会爆炸，影响周围的球体"""
    def __init__(self, x, y):
        super().__init__(x, y, 200, (255, 0, 0))  # 炸弹球体的颜色固定为红色