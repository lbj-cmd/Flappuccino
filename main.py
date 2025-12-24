import pygame, sys, time, random, colorsys, math
from pygame.math import Vector2
from pygame.locals import *
from player import Player
from background import Background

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
    # 天赋系统
    talents = [
        {'name': 'Double Jump', 'description': '允许二段跳', 'icon': None, 'effect': 'double_jump', 'activated': False},
        {'name': 'Magnet', 'description': '豆子会自动飞向玩家', 'icon': None, 'effect': 'magnet', 'activated': False},
        {'name': 'Thick Skin', 'description': '抵挡一次死亡', 'icon': None, 'effect': 'thick_skin', 'activated': False},
        {'name': 'Feather', 'description': '重力减半', 'icon': None, 'effect': 'feather', 'activated': False},
        {'name': 'Speed Boost', 'description': '移动速度增加', 'icon': None, 'effect': 'speed_boost', 'activated': False},
        {'name': 'Bean Magnet', 'description': '豆子吸引力增强', 'icon': None, 'effect': 'bean_magnet', 'activated': False},
        {'name': 'Health Regen', 'description': '生命值自动恢复', 'icon': None, 'effect': 'health_regen', 'activated': False},
        {'name': 'Jump Boost', 'description': '跳跃力量增加', 'icon': None, 'effect': 'jump_boost', 'activated': False},
        {'name': 'Invincibility', 'description': '短暂无敌', 'icon': None, 'effect': 'invincibility', 'activated': False},
        {'name': 'Score Multiplier', 'description': '分数翻倍', 'icon': None, 'effect': 'score_multiplier', 'activated': False}
    ]
    acquired_talents = []
    card_drawing = False
    current_cards = []
    # 天赋效果相关变量
    double_jump_available = False
    thick_skin_used = False
    gravity_scale = 1.0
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
                jump = True
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                clicked = True
            if clicked and mouseY < DISPLAY.get_height() - 90:
                jump = True
            if event.type==QUIT:
                pygame.quit()
                sys.exit()
        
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
        pygame.draw.rect(DISPLAY,(81,48,20),(21,437,150*(health/100),25))
        beanCountDisplay = font_small.render(str(beanCount).zfill(7), True, (0,0,0))
        DISPLAY.blit(beanCountDisplay, (72, 394))
        if dead:
            DISPLAY.blit(retry_button, (4, 4))
            deathMessage = font_small.render("RETRY", True, (0, 0, 0))
            DISPLAY.blit(deathMessage, (24, 8))
        
        # 显示已获得的天赋图标在左上角
        icon_size = 30
        icon_spacing = 10
        start_x = 10
        start_y = 10
        
        for i, talent in enumerate(acquired_talents):
            icon_x = start_x + i * (icon_size + icon_spacing)
            icon_y = start_y
            
            # 绘制天赋图标背景
            pygame.draw.rect(DISPLAY, (100, 100, 100), (icon_x, icon_y, icon_size, icon_size))
            pygame.draw.rect(DISPLAY, WHITE, (icon_x, icon_y, icon_size, icon_size), 2)
            
            # 绘制天赋名称（简化显示）
            name_text = font_20.render(talent['name'][0], True, WHITE)
            DISPLAY.blit(name_text, (icon_x + icon_size/2 - name_text.get_width()/2, icon_y + icon_size/2 - name_text.get_height()/2))
        
        # 显示抽卡UI
        if card_drawing:
            # 半透明背景
            overlay = pygame.Surface((DISPLAY.get_width(), DISPLAY.get_height()))
            overlay.set_alpha(128)
            overlay.fill((0, 0, 0))
            DISPLAY.blit(overlay, (0, 0))
            
            # 显示标题
            title = font_small.render("选择一个天赋", True, WHITE)
            DISPLAY.blit(title, (DISPLAY.get_width()/2 - title.get_width()/2, 100))
            
            # 显示三张卡牌
            card_width = 150
            card_height = 200
            card_spacing = 20
            start_x = DISPLAY.get_width()/2 - (card_width * 1.5 + card_spacing)
            
            for i, card in enumerate(current_cards):
                card_x = start_x + i * (card_width + card_spacing)
                card_y = DISPLAY.get_height()/2 - card_height/2
                
                # 绘制卡牌背景
                pygame.draw.rect(DISPLAY, (100, 100, 100), (card_x, card_y, card_width, card_height))
                pygame.draw.rect(DISPLAY, WHITE, (card_x, card_y, card_width, card_height), 2)
                
                # 绘制卡牌内容
                name_text = font_20.render(card['name'], True, WHITE)
                desc_text = font_20.render(card['description'], True, (200, 200, 200))
                
                DISPLAY.blit(name_text, (card_x + card_width/2 - name_text.get_width()/2, card_y + 20))
                DISPLAY.blit(desc_text, (card_x + card_width/2 - desc_text.get_width()/2, card_y + 60))
                
                # 检测点击卡牌
                if clicked and checkCollisions(mouseX, mouseY, 3, 3, card_x, card_y, card_width, card_height):
                    # 激活天赋
                    card['activated'] = True
                    acquired_talents.append(card)
                    pygame.mixer.Sound.play(upgradefx)
                    
                    # 结束抽卡
                    card_drawing = False
                    current_cards = []
        
        # 更新天赋效果
        # 二段跳天赋
        double_jump_available = any(talent['effect'] == 'double_jump' and talent['activated'] for talent in talents)
        
        # 羽毛天赋：重力减半
        if any(talent['effect'] == 'feather' and talent['activated'] for talent in talents):
            gravity_scale = 0.5
        else:
            gravity_scale = 1.0
            
        height = round(-(player.position.y - startingHeight)/DISPLAY.get_height())
 
        player.position.x += player.velocity.x*dt
        if player.position.x + player.currentSprite.get_size()[0] > 640:
            player.velocity.x = -abs(player.velocity.x)
            player.currentSprite = player.leftSprite
            rotOffset = 5
        if player.position.x < 0:
            player.velocity.x = abs(player.velocity.x)
            player.currentSprite = player.rightSprite
            rotOffset = -5
        # 处理跳跃逻辑
        if jump and not dead:
            if player.velocity.y >= 0 and double_jump_available:
                # 二段跳
                player.velocity.y = -flapForce
                double_jump_available = False
                pygame.mixer.Sound.play(flapfx)
            elif player.velocity.y < 0:
                # 普通跳跃
                player.velocity.y = -flapForce
                double_jump_available = True
                pygame.mixer.Sound.play(flapfx)
        
        # 应用重力（考虑羽毛天赋）
        player.position.y += player.velocity.y*dt
        player.velocity.y = clamp(player.velocity.y + player.acceleration*dt*gravity_scale, -99999999999, 50)

        # 处理生命值逻辑
        health -= 0.2*dt
        
        # 处理死亡逻辑（考虑厚皮天赋）
        if health <= 0 and not dead:
            if any(talent['effect'] == 'thick_skin' and talent['activated'] for talent in talents) and not thick_skin_used:
                # 使用厚皮天赋
                thick_skin_used = True
                health = 100
                pygame.mixer.Sound.play(upgradefx)
            else:
                dead = True
                pygame.mixer.Sound.play(deadfx)
            

        for bean in beans:
            if bean.position.y + camOffset + 90 > DISPLAY.get_height():
                bean.position.y -= DISPLAY.get_height()*2
                bean.position.x = random.randrange(0, DISPLAY.get_width() - bean.sprite.get_width())
                
            # 磁铁天赋效果：豆子自动飞向玩家
            if any(talent['effect'] == 'magnet' and talent['activated'] for talent in talents):
                # 计算豆子到玩家的向量
                dx = player.position.x + player.currentSprite.get_width()/2 - (bean.position.x + bean.sprite.get_width()/2)
                dy = player.position.y + player.currentSprite.get_height()/2 - (bean.position.y + bean.sprite.get_height()/2)
                distance = math.sqrt(dx**2 + dy**2)
                
                # 如果豆子在一定范围内，向玩家移动
                if distance < 200:
                    speed = 5 * dt
                    bean.position.x += dx/distance * speed
                    bean.position.y += dy/distance * speed
                
            if (checkCollisions(player.position.x, player.position.y, player.currentSprite.get_width(), player.currentSprite.get_height(), bean.position.x, bean.position.y, bean.sprite.get_width(), bean.sprite.get_height())):
                dead = False
                pygame.mixer.Sound.play(beanfx)
                beanCount += 1
                health = 100
                bean.position.y -= DISPLAY.get_height() - random.randrange(0, 200)
                bean.position.x = random.randrange(0, DISPLAY.get_width() - bean.sprite.get_width())
                
                # 检查是否收集够10个豆子
                if beanCount % 10 == 0 and not card_drawing:
                    card_drawing = True
                    beanCount = 0  # 豆子清零
                    # 随机选择3张天赋卡牌
                    current_cards = random.sample(talents, 3)

        if dead and clicked and checkCollisions(mouseX, mouseY, 3, 3, 4, 4, retry_button.get_width(), retry_button.get_height()):
            health = 100
            player.velocity.xy = 3, 0
            player.position.xy = 295, 100
            player.currentSprite = player.rightSprite
            beanCount = 0
            height = 0
            flapForce = 3
            beanMultiplier = 5
            beans = []
            for i in range(5): beans.append(Bean())
            for bean in beans:
                bean.position.xy = random.randrange(0, DISPLAY.get_width() - bean.sprite.get_width()), beans.index(bean)*-200 - player.position.y
            pygame.mixer.Sound.play(upgradefx)
            dead = False         

        
        bg[0].position = camOffset + round(player.position.y/DISPLAY.get_height())*DISPLAY.get_height()
        bg[1].position = bg[0].position + DISPLAY.get_height() 
        bg[2].position = bg[0].position - DISPLAY.get_height()
        
        pygame.display.update()
        pygame.time.delay(10)

if __name__ == "__main__":
    main()
