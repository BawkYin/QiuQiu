import random
import pygame


class BaseBall:
    def __init__(self, x, y, mass, color):
        # 中心坐标
        self.x: float = x
        self.y: float = y

        # 质量和密度
        self.mass: float = mass
        self.density: float = 1
        
        # 颜色
        self.color: tuple = color
        
    def draw(self, screen):
        """在屏幕上绘制球体"""
        pygame.draw.circle(screen, self.color, (self.x, self.y),  self.get_radius())

    
    def get_radius(self) -> float:
        """根据质量和密度计算球体的半径"""
        return (self.mass / self.density) ** 0.5


class PlayerBall(BaseBall):
    def __init__(self, x, y, mass):
        super().__init__(x, y, mass, self.get_random_color())
        self.base_speed = 20  # 基础速度

    def move(self):
        """移动球体"""
        mouse_x, mouse_y = pygame.mouse.get_pos()
        dx = mouse_x - self.x
        dy = mouse_y - self.y
        distance = (dx ** 2 + dy ** 2) ** 0.5

        if distance > self.get_radius() / 2:  # 只有当鼠标位置与球体中心的距离大于球体半径的一半时才移动
            speed = self.get_speed()
            self.x += (speed * dx / distance)
            self.y += (speed * dy / distance)

    def get_random_color(self) -> tuple:
        return (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
    
    def get_speed(self) -> float:
        """根据质量计算球体的速度"""
        return self.base_speed / (self.mass ** 0.5)
    
    


class FoodBall(BaseBall):
    def __init__(self, x, y, mass):
        super().__init__(x, y, mass, self.get_random_color())

    def get_random_color(self) -> tuple:
        return (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))