import pygame
from event_bus import event_bus

class Notification:
    def __init__(self, title, message, duration=3):
        self.title = title
        self.message = message
        self.duration = duration
        self.animation_time = 0.5
        self.visible_time = duration - 2 * self.animation_time
        self.start_time = None
        self.state = 'hidden'  # hidden, entering, visible, exiting

class NotificationManager:
    def __init__(self):
        self.notifications = []
        self.current_notification = None
        self.font = None
        self.font_small = None
        self.setup_listeners()
    
    def init_fonts(self):
        self.font = pygame.font.SysFont('simhei', 24)
        self.font_small = pygame.font.SysFont('simhei', 16)
    
    def setup_listeners(self):
        event_bus.subscribe('achievement_unlocked', self.on_achievement_unlocked)
    
    def on_achievement_unlocked(self, achievement):
        title = "成就解锁!"
        message = f"{achievement.name}: {achievement.description}"
        self.add_notification(title, message)
    
    def add_notification(self, title, message, duration=3):
        notification = Notification(title, message, duration)
        self.notifications.append(notification)
        if not self.current_notification:
            self.next_notification()
    
    def next_notification(self):
        if self.notifications:
            self.current_notification = self.notifications.pop(0)
            self.current_notification.start_time = pygame.time.get_ticks()
            self.current_notification.state = 'entering'
        else:
            self.current_notification = None
    
    def update(self, dt):
        if self.current_notification:
            elapsed = (pygame.time.get_ticks() - self.current_notification.start_time) / 1000
            
            if self.current_notification.state == 'entering':
                if elapsed >= self.current_notification.animation_time:
                    self.current_notification.state = 'visible'
                    self.current_notification.start_time = pygame.time.get_ticks()
            
            elif self.current_notification.state == 'visible':
                if elapsed >= self.current_notification.visible_time:
                    self.current_notification.state = 'exiting'
                    self.current_notification.start_time = pygame.time.get_ticks()
            
            elif self.current_notification.state == 'exiting':
                if elapsed >= self.current_notification.animation_time:
                    self.current_notification = None
                    self.next_notification()
    
    def draw(self, display):
        if self.current_notification:
            elapsed = (pygame.time.get_ticks() - self.current_notification.start_time) / 1000
            
            # 计算位置和透明度
            if self.current_notification.state == 'entering':
                progress = elapsed / self.current_notification.animation_time
                y = -100 + progress * 100
                alpha = int(progress * 255)
            elif self.current_notification.state == 'visible':
                y = 0
                alpha = 255
            elif self.current_notification.state == 'exiting':
                progress = elapsed / self.current_notification.animation_time
                y = progress * 100
                alpha = int((1 - progress) * 255)
            else:
                return
            
            # 创建通知框
            title_surf = self.font.render(self.current_notification.title, True, (255, 255, 255))
            message_surf = self.font_small.render(self.current_notification.message, True, (255, 255, 255))
            
            width = max(title_surf.get_width(), message_surf.get_width()) + 40
            height = title_surf.get_height() + message_surf.get_height() + 30
            
            # 创建半透明背景
            background = pygame.Surface((width, height), pygame.SRCALPHA)
            background.fill((0, 0, 0, 180))
            pygame.draw.rect(background, (255, 200, 0), background.get_rect(), 2)
            
            # 绘制到屏幕
            x = (display.get_width() - width) // 2
            
            # 应用透明度
            background.set_alpha(alpha)
            title_surf.set_alpha(alpha)
            message_surf.set_alpha(alpha)
            
            display.blit(background, (x, y))
            display.blit(title_surf, (x + 20, y + 10))
            display.blit(message_surf, (x + 20, y + 10 + title_surf.get_height() + 10))

# 创建全局通知管理器实例
notification_manager = NotificationManager()