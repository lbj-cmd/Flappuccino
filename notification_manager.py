import pygame
from event_bus import event_bus

class Notification:
    def __init__(self, title, message, duration=3000):
        self.title = title
        self.message = message
        self.duration = duration
        self.start_time = pygame.time.get_ticks()
        self.animation_start = self.start_time
        self.animation_duration = 500
        self.width = 300
        self.height = 80
        self.x = (pygame.display.get_surface().get_width() - self.width) // 2
        self.y = -self.height
        self.target_y = 20
        self.visible = True

    def update(self):
        current_time = pygame.time.get_ticks()
        animation_progress = min(1, (current_time - self.animation_start) / self.animation_duration)
        
        # Slide in animation
        if animation_progress < 0.5:
            self.y = -self.height + (self.target_y + self.height) * (animation_progress * 2)
        # Slide out animation
        elif current_time - self.start_time >= self.duration - self.animation_duration:
            slide_out_progress = min(1, (current_time - (self.start_time + self.duration - self.animation_duration)) / self.animation_duration)
            self.y = self.target_y - (self.target_y + self.height) * (slide_out_progress * 2)
        # Stay at target position
        else:
            self.y = self.target_y
        
        # Check if notification should be hidden
        if current_time - self.start_time >= self.duration:
            self.visible = False

    def draw(self, surface, font):
        if not self.visible:
            return
        
        # Create semi-transparent background
        background = pygame.Surface((self.width, self.height))
        background.set_alpha(220)
        background.fill((50, 50, 50))
        
        # Draw title
        title_text = font.render(self.title, True, (255, 255, 255))
        title_rect = title_text.get_rect(centerx=self.width // 2, y=10)
        
        # Draw message
        message_text = font.render(self.message, True, (200, 200, 200))
        message_rect = message_text.get_rect(centerx=self.width // 2, y=45)
        
        # Draw border
        border_rect = pygame.Rect(0, 0, self.width, self.height)
        border_rect.center = (self.x + self.width // 2, self.y + self.height // 2)
        
        # Blit everything to the surface
        surface.blit(background, (self.x, self.y))
        surface.blit(title_text, (self.x + title_rect.x, self.y + title_rect.y))
        surface.blit(message_text, (self.x + message_rect.x, self.y + message_rect.y))
        pygame.draw.rect(surface, (255, 255, 255), border_rect, 2)

class NotificationManager:
    _instance = None
    _queue = []
    _current_notification = None
    _font = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._setup_event_listeners()
            cls._instance._font = None
        return cls._instance

    def _setup_event_listeners(self):
        event_bus.subscribe('achievement_unlocked', self._handle_achievement_unlocked)

    def _handle_achievement_unlocked(self, achievement):
        # 根据成就类型分类显示
        if "跳跃" in achievement.name or "跳跃" in achievement.description:
            category = "跳跃成就"
        elif "存活" in achievement.name or "存活" in achievement.description:
            category = "存活成就"
        elif "收集" in achievement.name or "收集" in achievement.description:
            category = "收集成就"
        elif "飞行" in achievement.name or "飞行" in achievement.description:
            category = "飞行成就"
        elif "连续" in achievement.name or "连续" in achievement.description:
            category = "连续成就"
        else:
            category = "其他成就"
        
        notification = Notification(f"{category}解锁!", f"{achievement.name}: {achievement.description}")
        self._queue.append(notification)

    def update(self):
        # Initialize font if not done yet
        if not self._font:
            try:
                # Use system font that supports Chinese
                self._font = pygame.font.SysFont('simhei', 16)
            except:
                # Fallback to default font
                self._font = pygame.font.Font(None, 16)
        
        # Handle notification queue
        if self._current_notification:
            self._current_notification.update()
            if not self._current_notification.visible:
                self._current_notification = None
        elif self._queue:
            self._current_notification = self._queue.pop(0)

    def draw(self, surface):
        if self._current_notification and self._font:
            self._current_notification.draw(surface, self._font)

# Global notification manager instance
notification_manager = NotificationManager()