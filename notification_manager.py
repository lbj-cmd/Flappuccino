import pygame
from event_bus import EventBus

class NotificationManager:
    _instance = None
    _notification_queue = []
    _current_notification = None
    _notification_duration = 3000  # 3 seconds
    _animation_duration = 500  # 0.5 seconds
    _start_time = 0
    _animation_state = 'idle'  # 'idle', 'entering', 'displaying', 'exiting'
    _screen_width = 640
    _screen_height = 480

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(NotificationManager, cls).__new__(cls)
            cls._instance._setup_event_listeners()
            cls._instance._init_font()
        return cls._instance

    def _setup_event_listeners(self):
        event_bus = EventBus()
        event_bus.subscribe('achievement_unlocked', self._handle_achievement_unlocked)

    def _init_font(self):
        self._font = pygame.font.Font('data/fonts/font.otf', 24)
        self._small_font = pygame.font.Font('data/fonts/font.otf', 16)

    def _handle_achievement_unlocked(self, achievement):
        notification = {
            'type': 'achievement',
            'title': '成就解锁!',
            'message': f"{achievement['name']}: {achievement['description']}",
            'icon': None,  # We can add icons later
            'achievement_id': achievement['id']
        }
        self._notification_queue.append(notification)

    def update(self, current_time):
        if self._current_notification is None and self._notification_queue:
            self._current_notification = self._notification_queue.pop(0)
            self._start_time = current_time
            self._animation_state = 'entering'
        elif self._current_notification is not None:
            elapsed_time = current_time - self._start_time
            if self._animation_state == 'entering':
                if elapsed_time >= self._animation_duration:
                    self._animation_state = 'displaying'
                    self._start_time = current_time
            elif self._animation_state == 'displaying':
                if elapsed_time >= self._notification_duration:
                    self._animation_state = 'exiting'
                    self._start_time = current_time
            elif self._animation_state == 'exiting':
                if elapsed_time >= self._animation_duration:
                    self._current_notification = None
                    self._animation_state = 'idle'

    def draw(self, display):
        if self._current_notification is not None:
            current_time = pygame.time.get_ticks()
            elapsed_time = current_time - self._start_time
            
            # Calculate animation progress
            if self._animation_state == 'entering':
                progress = min(elapsed_time / self._animation_duration, 1.0)
                y_pos = -100 + progress * 120
            elif self._animation_state == 'exiting':
                progress = min(elapsed_time / self._animation_duration, 1.0)
                y_pos = 20 - progress * 120
            else:  # displaying
                y_pos = 20
            
            # Create notification surface
            title_surf = self._font.render(self._current_notification['title'], True, (255, 255, 255))
            message_surf = self._small_font.render(self._current_notification['message'], True, (255, 255, 255))
            
            padding = 10
            width = max(title_surf.get_width(), message_surf.get_width()) + 2 * padding
            height = title_surf.get_height() + message_surf.get_height() + 3 * padding
            
            notification_surf = pygame.Surface((width, height))
            notification_surf.fill((0, 0, 0, 0))
            notification_surf.set_colorkey((0, 0, 0, 0))
            
            # Draw background
            background_surf = pygame.Surface((width, height))
            background_surf.fill((50, 50, 50))
            background_surf.set_alpha(200)
            notification_surf.blit(background_surf, (0, 0))
            
            # Draw title and message
            notification_surf.blit(title_surf, (padding, padding))
            notification_surf.blit(message_surf, (padding, title_surf.get_height() + 2 * padding))
            
            # Draw border
            pygame.draw.rect(notification_surf, (255, 215, 0), (0, 0, width, height), 2)
            
            # Position at top center
            x_pos = (self._screen_width - width) // 2
            display.blit(notification_surf, (x_pos, y_pos))

    def get_queue_size(self):
        return len(self._notification_queue) + (1 if self._current_notification is not None else 0)