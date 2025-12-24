import pygame
import sys
from notification_manager import NotificationManager
from event_bus import EventBus

pygame.init()
DISPLAY = pygame.display.set_mode((640, 480), 0, 32)
pygame.display.set_caption('测试通知系统')

notification_manager = NotificationManager()
event_bus = EventBus()

# 模拟解锁成就
achievement = {
    'id': 1,
    'name': '新手起步',
    'description': '完成第一次跳跃'
}
event_bus.publish('achievement_unlocked', achievement)

# 游戏循环
running = True
while running:
    current_time = pygame.time.get_ticks()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    DISPLAY.fill((0, 0, 0))
    
    # 更新和绘制通知
    notification_manager.update(current_time)
    notification_manager.draw(DISPLAY)
    
    pygame.display.update()
    pygame.time.delay(10)

pygame.quit()
sys.exit()