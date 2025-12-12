import pygame
import sys
from event_bus import event_bus
from notification_manager import init_notification_manager, notification_manager

# 初始化pygame
pygame.init()

# 设置显示窗口
DISPLAY = pygame.display.set_mode((640, 480), 0, 32)
pygame.display.set_caption('成就系统测试')

# 初始化通知管理器
init_notification_manager(DISPLAY)

# 测试成就解锁
event_bus.publish('achievement_unlocked', {
    'id': 'first_jump',
    'name': '首次跳跃',
    'description': '完成第一次跳跃'
})

# 主循环
clock = pygame.time.Clock()
running = True
start_time = pygame.time.get_ticks()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    DISPLAY.fill((231, 205, 183))
    
    # 更新和绘制通知
    if notification_manager:
        notification_manager.update()
        notification_manager.draw()
    
    pygame.display.update()
    clock.tick(60)
    
    # 5秒后自动关闭
    if pygame.time.get_ticks() - start_time > 5000:
        running = False

pygame.quit()
sys.exit()