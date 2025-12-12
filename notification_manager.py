import pygame
import time
from event_bus import event_bus

class Notification:
    def __init__(self, title, message, duration=3):
        self.title = title
        self.message = message
        self.duration = duration
        self.start_time = None
        self.visible = False
        self.animation_progress = 0

class NotificationManager:
    def __init__(self, display):
        self.display = display
        self.notification_queue = []
        self.current_notification = None
        self.font_title = pygame.font.Font('data/fonts/font.otf', 32)
        self.font_message = pygame.font.Font('data/fonts/font.otf', 20)
        self.setup_event_listeners()
    
    def setup_event_listeners(self):
        event_bus.subscribe('achievement_unlocked', self.on_achievement_unlocked)
    
    def on_achievement_unlocked(self, data):
        title = f"成就解锁: {data['name']}"
        message = data['description']
        self.add_notification(title, message)
    
    def add_notification(self, title, message, duration=3):
        notification = Notification(title, message, duration)
        self.notification_queue.append(notification)
    
    def update(self):
        # 如果没有当前通知，且队列中有通知，则取出一个
        if not self.current_notification and self.notification_queue:
            self.current_notification = self.notification_queue.pop(0)
            self.current_notification.start_time = time.time()
            self.current_notification.visible = True
            self.current_notification.animation_progress = 0
        
        # 更新当前通知的状态
        if self.current_notification:
            elapsed_time = time.time() - self.current_notification.start_time
            total_duration = self.current_notification.duration + 1  # 1秒动画时间
            
            if elapsed_time < 0.5:  # 滑入动画
                self.current_notification.animation_progress = elapsed_time / 0.5
            elif elapsed_time < self.current_notification.duration + 0.5:  # 保持显示
                self.current_notification.animation_progress = 1
            elif elapsed_time < total_duration:  # 滑出动画
                self.current_notification.animation_progress = 1 - (elapsed_time - (self.current_notification.duration + 0.5)) / 0.5
            else:  # 通知结束
                self.current_notification = None
    
    def draw(self):
        if self.current_notification and self.current_notification.animation_progress > 0:
            # 计算通知位置和透明度
            progress = self.current_notification.animation_progress
            screen_width = self.display.get_width()
            notification_width = 400
            notification_height = 100
            x = (screen_width - notification_width) // 2
            y = 20 - (1 - progress) * (notification_height + 20)
            
            # 创建通知背景
            background = pygame.Surface((notification_width, notification_height), pygame.SRCALPHA)
            background.fill((50, 50, 50, 200 + progress * 55))  # 从半透明到不透明
            
            # 创建标题和消息文本
            title_surface = self.font_title.render(self.current_notification.title, True, (255, 215, 0))
            message_surface = self.font_message.render(self.current_notification.message, True, (255, 255, 255))
            
            # 绘制通知
            self.display.blit(background, (x, y))
            self.display.blit(title_surface, (x + 20, y + 20))
            self.display.blit(message_surface, (x + 20, y + 60))
            
            # 绘制边框
            pygame.draw.rect(self.display, (255, 215, 0), (x, y, notification_width, notification_height), 2)

# 创建全局通知管理器实例（需要在main.py中初始化）
notification_manager = None

def init_notification_manager(display):
    global notification_manager
    notification_manager = NotificationManager(display)