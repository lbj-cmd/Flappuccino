import pygame, sys, time, random, colorsys, math
from pygame.math import Vector2
from pygame.locals import *
from player import Player
from background import Background
from button import Button
from bean import Bean
from utils import clamp
from utils import checkCollisions


def main():
    pygame.init()
    # set the display
    DISPLAY=pygame.display.set_mode((640,480),0,32)
    pygame.display.set_caption('Flappuccino')
    pygame.display.set_icon(Bean().sprite)
    # get fonts
    font = pygame.font.Font('data/fonts/font.otf', 100)
    font_small = pygame.font.Font('data/fonts/font.otf', 32)
    font_20 = pygame.font.Font('data/fonts/font.otf', 20)
    # get some images
    shop = pygame.image.load('data/gfx/shop.png')
    shop_bg = pygame.image.load('data/gfx/shop_bg.png')
    retry_button = pygame.image.load('data/gfx/retry_button.png')
    logo = pygame.image.load('data/gfx/logo.png')
    title_bg = pygame.image.load('data/gfx/bg.png')
    title_bg.fill((255, 30.599999999999998, 0.0), special_flags=pygame.BLEND_ADD)
    shadow = pygame.image.load('data/gfx/shadow.png')
    # get sounds
    flapfx = pygame.mixer.Sound("data/sfx/flap.wav")
    upgradefx = pygame.mixer.Sound("data/sfx/upgrade.wav")
    beanfx = pygame.mixer.Sound("data/sfx/bean.wav")
    deadfx = pygame.mixer.Sound("data/sfx/dead.wav")
    # colors
    WHITE=(255,255,255) # constant
    # variables
    rotOffset = -5
    # creating a new object player
    player = Player()
    beans = []
    buttons = []
    # adding three buttons
    for i in range(3): buttons.append(Button())
    # now simply loading images based off of indexes in the list
    buttons[0].typeIndicatorSprite = pygame.image.load('data/gfx/flap_indicator.png')
    buttons[0].price = 5   
    buttons[1].typeIndicatorSprite = pygame.image.load('data/gfx/speed_indicator.png')
    buttons[1].price = 5 
    buttons[2].typeIndicatorSprite = pygame.image.load('data/gfx/beanup_indicator.png')
    buttons[2].price = 30
    # getting 5 beans
    for i in range(5): beans.append(Bean())
    # now looping through the beans list
    for bean in beans:
        bean.position.xy = random.randrange(0, DISPLAY.get_width() - bean.sprite.get_width()), beans.index(bean)*-200 - player.position.y
    # creating a list of backgrounds, with each index being an object
    bg = [Background(), Background(), Background()]
    # some variables that we need
    beanCount = 0
    startingHeight = player.position.y
    height = 0
    health = 100
    flapForce = 3
    beanMultiplier = 5
    dead = False
    
    # 环形缓冲区实现
    BUFFER_SIZE = 300
    frame_buffer = []
    buffer_index = 0
    max_buffer_size = BUFFER_SIZE
    
    # 回溯相关变量
    rewinding = False
    rewind_index = 0
    rewind_count = 0
    max_rewinds = 3
    speed_multiplier = 1.0
    rewind_speed = 3.0
    # we need the framerate and then the time
    framerate = 60
    last_time = time.time()
    splashScreenTimer = 0
    #splash screen
    # playing a sound
    pygame.mixer.Sound.play(flapfx)
    while splashScreenTimer < 100:
        dt = time.time() - last_time
        dt *= 60
        last_time = time.time()

        splashScreenTimer += dt

        for event in pygame.event.get():
            # if the user clicks the button
            if event.type==QUIT:
                pygame.quit()
                sys.exit()

        DISPLAY.fill((231, 205, 183))
        # fill the start message on the top of the game
        startMessage = font_small.render("POLYMARS", True, (171, 145, 123))
        DISPLAY.blit(startMessage, (DISPLAY.get_width()/2 - startMessage.get_width()/2, DISPLAY.get_height()/2 - startMessage.get_height()/2))
            
        # update display
        pygame.display.update()
        # wait for 10 seconds
        pygame.time.delay(10)
    
    titleScreen = True
    # title screen
    pygame.mixer.Sound.play(flapfx)
    while titleScreen:
        dt = time.time() - last_time
        dt *= 60
        last_time = time.time()
        # get the position of the mouse
        mouseX,mouseY = pygame.mouse.get_pos()  
        # getting the keys pressed
        clicked = False
        keys = pygame.key.get_pressed()
        # checking events
        for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                clicked = True
            # if the player quits
            if event.type==QUIT:
                pygame.quit()
                sys.exit()
        # so the user clicked, and by any change the mouse's position was on the buttons
        if (clicked and checkCollisions(mouseX, mouseY, 3, 3, DISPLAY.get_width()/2 - retry_button.get_width()/2, 288, retry_button.get_width(), retry_button.get_height())):
            clicked = False
            pygame.mixer.Sound.play(upgradefx)
            titleScreen = False

        DISPLAY.fill(WHITE)
        DISPLAY.blit(title_bg, (0,0)) 
        DISPLAY.blit(shadow, (0,0)) 
        DISPLAY.blit(logo, (DISPLAY.get_width()/2 - logo.get_width()/2, DISPLAY.get_height()/2 - logo.get_height()/2 + math.sin(time.time()*5)*5 - 25)) 
        DISPLAY.blit(retry_button, (DISPLAY.get_width()/2 - retry_button.get_width()/2, 288))
        startMessage = font_small.render("START", True, (0, 0, 0))
        DISPLAY.blit(startMessage, (DISPLAY.get_width()/2 - startMessage.get_width()/2, 292))

        pygame.display.update()
        pygame.time.delay(10)

    # the main game loop
    while True:
        dt = time.time() - last_time
        dt *= 60
        last_time = time.time()
        # again, get the position
        mouseX,mouseY = pygame.mouse.get_pos()

        jump = False
        clicked = False
        keys = pygame.key.get_pressed()
        # get events
        for event in pygame.event.get():
            if event.type==pygame.KEYDOWN and event.key==K_SPACE:
                if not dead and not rewinding:
                    jump = True
                elif dead and not rewinding and rewind_count < max_rewinds:
                    # 死亡后按住空格键启动倒带模式
                    rewinding = True
                    rewind_index = len(frame_buffer) - 1
                    # 根据回溯次数设置倒带速度
                    if rewind_count == 0:
                        rewind_speed = 3.0
                    elif rewind_count == 1:
                        rewind_speed = 2.0
                    else:
                        rewind_speed = 1.5
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                clicked = True
            if clicked and mouseY < DISPLAY.get_height() - 90:
                jump = True
            if event.type==QUIT:
                pygame.quit()
                sys.exit()
        
        # 倒带模式下需要按住空格键才继续倒带
        if rewinding and not keys[K_SPACE]:
            # 松开空格键，停止倒带
            rewinding = False
            rewind_count += 1
            # 降低玩家速度8%
            player.velocity.x *= 0.92
            speed_multiplier = player.velocity.x / 3.0  # 3.0是初始速度
        
        camOffset = -player.position.y + DISPLAY.get_height()/2 - player.currentSprite.get_size()[1]/2
        
        DISPLAY.fill(WHITE)
        for o in bg:
            o.setSprite(((player.position.y/50) % 100) / 100)
            DISPLAY.blit(o.sprite, (0, o.position))

        color = colorsys.hsv_to_rgb(((player.position.y/50) % 100) / 100,0.5,0.5)
        currentHeightMarker = font.render(str(height), True, (color[0]*255, color[1]*255, color[2]*255, 50 ))
        DISPLAY.blit(currentHeightMarker, (DISPLAY.get_width()/2 - currentHeightMarker.get_width()/2, camOffset + round((player.position.y - startingHeight)/DISPLAY.get_height())*DISPLAY.get_height() + player.currentSprite.get_height() - 40))
        
        for bean in beans:
            DISPLAY.blit(bean.sprite, (bean.position.x, bean.position.y + camOffset))
        
        DISPLAY.blit(pygame.transform.rotate(player.currentSprite, clamp(player.velocity.y, -10, 5)*rotOffset), (player.position.x,player.position.y + camOffset))
        DISPLAY.blit(shop_bg, (0, 0))
        pygame.draw.rect(DISPLAY,(81,48,20),(21,437,150*(health/100),25))
        DISPLAY.blit(shop, (0, 0))
        
        for button in buttons:
            DISPLAY.blit(button.sprite, (220 + (buttons.index(button)*125), 393))
            priceDisplay = font_small.render(str(button.price), True, (0,0,0))
            DISPLAY.blit(priceDisplay, (262 + (buttons.index(button)*125), 408))
            levelDisplay = font_20.render('Lvl. ' + str(button.level), True, (200,200,200))
            DISPLAY.blit(levelDisplay, (234 + (buttons.index(button)*125), 441))
            DISPLAY.blit(button.typeIndicatorSprite, (202 + (buttons.index(button)*125), 377))
        beanCountDisplay = font_small.render(str(beanCount).zfill(7), True, (0,0,0))
        DISPLAY.blit(beanCountDisplay, (72, 394))
        if dead:
            # 倒带模式下不显示Game Over
            if not rewinding:
                DISPLAY.blit(retry_button, (4, 4))
                deathMessage = font_small.render("RETRY", True, (0, 0, 0))
                DISPLAY.blit(deathMessage, (24, 8))
        
        # 屏幕变灰效果（倒带模式下）
        if rewinding:
            # 创建一个半透明的灰色表面
            gray_surface = pygame.Surface((DISPLAY.get_width(), DISPLAY.get_height()))
            gray_surface.fill((128, 128, 128))
            gray_surface.set_alpha(128)  # 半透明
            DISPLAY.blit(gray_surface, (0, 0))
        
        # UI显示剩余回溯次数
        rewinds_left = max_rewinds - rewind_count
        rewind_text = font_20.render(f"Rewinds: {rewinds_left}/{max_rewinds}", True, (0, 0, 0))
        DISPLAY.blit(rewind_text, (10, 10))
        
        # UI显示当前速度比例
        speed_text = font_20.render(f"Speed: {int(speed_multiplier * 100)}%", True, (0, 0, 0))
        DISPLAY.blit(speed_text, (10, 40))
        
        # 倒带模式下显示提示
        if rewinding:
            rewind_prompt = font_small.render("HOLD SPACE TO REWIND", True, (255, 0, 0))
            DISPLAY.blit(rewind_prompt, (DISPLAY.get_width()/2 - rewind_prompt.get_width()/2, DISPLAY.get_height()/2 - 50))
            rewind_release_prompt = font_20.render("RELEASE TO RESUME", True, (255, 0, 0))
            DISPLAY.blit(rewind_release_prompt, (DISPLAY.get_width()/2 - rewind_release_prompt.get_width()/2, DISPLAY.get_height()/2))
        
        height = round(-(player.position.y - startingHeight)/DISPLAY.get_height())
        
        # 保存当前帧到环形缓冲区（非倒带状态下）
        if not rewinding:
            # 记录当前游戏状态
            frame_data = {
                'player_pos_x': player.position.x,
                'player_pos_y': player.position.y,
                'player_vel_x': player.velocity.x,
                'player_vel_y': player.velocity.y,
                'player_sprite': 'right' if player.currentSprite == player.rightSprite else 'left',
                'player_rot_offset': rotOffset,
                'health': health,
                'dead': dead,
                'bean_count': beanCount,
                'beans': []
            }
            
            # 保存所有豆子的位置
            for bean in beans:
                frame_data['beans'].append({
                    'x': bean.position.x,
                    'y': bean.position.y
                })
            
            # 保存到环形缓冲区
            if len(frame_buffer) < max_buffer_size:
                frame_buffer.append(frame_data)
            else:
                frame_buffer[buffer_index] = frame_data
                buffer_index = (buffer_index + 1) % max_buffer_size
 
        player.position.x += player.velocity.x*dt
        if player.position.x + player.currentSprite.get_size()[0] > 640:
            player.velocity.x = -abs(player.velocity.x)
            player.currentSprite = player.leftSprite
            rotOffset = 5
        if player.position.x < 0:
            player.velocity.x = abs(player.velocity.x)
            player.currentSprite = player.rightSprite
            rotOffset = -5
        if jump and not dead:
            player.velocity.y = -flapForce
            pygame.mixer.Sound.play(flapfx)
        player.position.y += player.velocity.y*dt
        player.velocity.y = clamp(player.velocity.y + player.acceleration*dt, -99999999999, 50)

        health -= 0.2*dt
        if health <= 0 and not dead:
            dead = True
            pygame.mixer.Sound.play(deadfx)
            
            # 死亡后等待用户按住空格键启动倒带模式（如果还有剩余回溯次数）
            if rewind_count < max_rewinds:
                # 不自动启动倒带模式，等待用户输入
                pass
            else:
                # 没有回溯次数，显示正常死亡界面
                pass
            

        # 倒带模式处理
        if rewinding and len(frame_buffer) > 0:
            # 倒放历史帧
            if rewind_index >= 0:
                # 获取当前要恢复的帧数据
                frame_data = frame_buffer[rewind_index]
                
                # 恢复玩家状态
                player.position.x = frame_data['player_pos_x']
                player.position.y = frame_data['player_pos_y']
                player.velocity.x = frame_data['player_vel_x']
                player.velocity.y = frame_data['player_vel_y']
                player.currentSprite = player.rightSprite if frame_data['player_sprite'] == 'right' else player.leftSprite
                rotOffset = frame_data['player_rot_offset']
                health = frame_data['health']
                dead = frame_data['dead']
                beanCount = frame_data['bean_count']
                
                # 恢复豆子状态
                for i in range(len(beans)):
                    if i < len(frame_data['beans']):
                        beans[i].position.x = frame_data['beans'][i]['x']
                        beans[i].position.y = frame_data['beans'][i]['y']
                
                # 根据倒带速度更新索引
                rewind_index = max(0, rewind_index - int(rewind_speed))
            else:
                # 倒带到最开始的帧
                rewind_index = 0
        
        for bean in beans:
            if bean.position.y + camOffset + 90 > DISPLAY.get_height():
                bean.position.y -= DISPLAY.get_height()*2
                bean.position.x = random.randrange(0, DISPLAY.get_width() - bean.sprite.get_width())
            if (checkCollisions(player.position.x, player.position.y, player.currentSprite.get_width(), player.currentSprite.get_height(), bean.position.x, bean.position.y, bean.sprite.get_width(), bean.sprite.get_height())):
                dead = False
                pygame.mixer.Sound.play(beanfx)
                beanCount += 1
                health = 100
                bean.position.y -= DISPLAY.get_height() - random.randrange(0, 200)
                bean.position.x = random.randrange(0, DISPLAY.get_width() - bean.sprite.get_width())

        for button in buttons:
            buttonX,buttonY = 220 + (buttons.index(button)*125), 393
            if clicked and not dead and checkCollisions(mouseX, mouseY, 3, 3, buttonX, buttonY, button.sprite.get_width(), button.sprite.get_height()):
                if (beanCount >= button.price):
                    pygame.mixer.Sound.play(upgradefx)
                    button.level += 1
                    beanCount -= button.price
                    button.price = round(button.price*2.5)
                    if (buttons.index(button) == 0):
                        flapForce *= 1.5
                    if (buttons.index(button) == 1):
                        player.velocity.x *= 1.5
                    if (buttons.index(button) == 2):
                        oldBeanMultipler = beanMultiplier
                        beanMultiplier += 10
                        for i in range(beanMultiplier):
                            beans.append(Bean())
                            beans[-1].position.xy = random.randrange(0, DISPLAY.get_width() - bean.sprite.get_width()), player.position.y - DISPLAY.get_height() - random.randrange(0, 200)
        
        if dead and clicked and checkCollisions(mouseX, mouseY, 3, 3, 4, 4, retry_button.get_width(), retry_button.get_height()):
            health = 100
            player.velocity.xy = 3, 0
            player.position.xy = 295, 100
            player.currentSprite = player.rightSprite
            beanCount = 0
            height = 0
            flapForce = 3
            beanMultiplier = 5
            buttons = []
            for i in range(3): buttons.append(Button())
            buttons[0].typeIndicatorSprite = pygame.image.load('data/gfx/flap_indicator.png')
            buttons[0].price = 5   
            buttons[1].typeIndicatorSprite = pygame.image.load('data/gfx/speed_indicator.png')
            buttons[1].price = 5 
            buttons[2].typeIndicatorSprite = pygame.image.load('data/gfx/beanup_indicator.png')
            buttons[2].price = 30
            beans = []
            for i in range(5): beans.append(Bean())
            for bean in beans:
                bean.position.xy = random.randrange(0, DISPLAY.get_width() - bean.sprite.get_width()), beans.index(bean)*-200 - player.position.y
            
            # 重置回溯相关变量
            frame_buffer = []
            buffer_index = 0
            rewinding = False
            rewind_index = 0
            rewind_count = 0
            speed_multiplier = 1.0
            rewind_speed = 3.0
            
            pygame.mixer.Sound.play(upgradefx)
            dead = False         

        
        bg[0].position = camOffset + round(player.position.y/DISPLAY.get_height())*DISPLAY.get_height()
        bg[1].position = bg[0].position + DISPLAY.get_height() 
        bg[2].position = bg[0].position - DISPLAY.get_height()
        
        pygame.display.update()
        pygame.time.delay(10)

if __name__ == "__main__":
    main()
