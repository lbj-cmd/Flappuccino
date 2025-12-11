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
    # Card colors
    CARD_COLOR = (200, 200, 200)
    CARD_HOVER_COLOR = (150, 150, 255)
    CARD_TEXT_COLOR = (0, 0, 0)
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
    paused = False
    # Talent cards
    talents = [
        {"name": "Double Jump", "description": "Allow double jump", "icon": None, "effect": "double_jump"},
        {"name": "Magnet", "description": "Beans attract to player", "icon": None, "effect": "magnet"},
        {"name": "Thick Skin", "description": "Resist one death", "icon": None, "effect": "thick_skin"},
        {"name": "Feather", "description": "Half gravity", "icon": None, "effect": "feather"}
    ]
    selected_cards = []
    acquired_talents = []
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
            if event.type==pygame.KEYDOWN and event.key==K_SPACE and not paused:
                jump = True
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                clicked = True
            if clicked and mouseY < DISPLAY.get_height() - 90 and not paused:
                jump = True
            if event.type==QUIT:
                pygame.quit()
                sys.exit()
        
        if not paused:
            camOffset = -player.position.y + DISPLAY.get_height()/2 - player.currentSprite.get_size()[1]/2
            
            DISPLAY.fill(WHITE)
            for o in bg:
                o.setSprite(((player.position.y/50) % 100) / 100)
                DISPLAY.blit(o.sprite, (0, o.position))

            # Draw acquired talent icons in top-left corner
            icon_size = 32
            icon_spacing = 5
            start_x = 10
            start_y = 10
            for talent in acquired_talents:
                # Create a simple icon for each talent
                icon_surface = pygame.Surface((icon_size, icon_size))
                icon_surface.fill((200, 200, 200))
                pygame.draw.rect(icon_surface, (0, 0, 0), (0, 0, icon_size, icon_size), 2)
                
                # Draw talent symbol
                if talent == "double_jump":
                    pygame.draw.circle(icon_surface, (0, 255, 0), (icon_size//2, icon_size//4), 5)
                    pygame.draw.circle(icon_surface, (0, 255, 0), (icon_size//2, 3*icon_size//4), 5)
                elif talent == "magnet":
                    pygame.draw.circle(icon_surface, (255, 0, 0), (icon_size//2, icon_size//2), 8)
                    pygame.draw.line(icon_surface, (255, 0, 0), (icon_size//2, 0), (icon_size//2, icon_size), 2)
                    pygame.draw.line(icon_surface, (255, 0, 0), (0, icon_size//2), (icon_size, icon_size//2), 2)
                elif talent == "thick_skin":
                    pygame.draw.rect(icon_surface, (0, 0, 255), (icon_size//4, icon_size//4, icon_size//2, icon_size//2))
                elif talent == "feather":
                    pygame.draw.polygon(icon_surface, (255, 255, 0), [(icon_size//2, 0), (icon_size, icon_size), (0, icon_size)])
                
                DISPLAY.blit(icon_surface, (start_x, start_y))
                start_x += icon_size + icon_spacing

            color = colorsys.hsv_to_rgb(((player.position.y/50) % 100) / 100,0.5,0.5)
            currentHeightMarker = font.render(str(height), True, (color[0]*255, color[1]*255, color[2]*255, 50 ))
            DISPLAY.blit(currentHeightMarker, (DISPLAY.get_width()/2 - currentHeightMarker.get_width()/2, camOffset + round((player.position.y - startingHeight)/DISPLAY.get_height())*DISPLAY.get_height() + player.currentSprite.get_height() - 40))
            
            for bean in beans:
                DISPLAY.blit(bean.sprite, (bean.position.x, bean.position.y + camOffset))
            
            DISPLAY.blit(pygame.transform.rotate(player.currentSprite, clamp(player.velocity.y, -10, 5)*rotOffset), (player.position.x,player.position.y + camOffset))
            beanCountDisplay = font_small.render(str(beanCount).zfill(7), True, (0,0,0))
            DISPLAY.blit(beanCountDisplay, (72, 394))
            if dead:
                DISPLAY.blit(retry_button, (4, 4))
                deathMessage = font_small.render("RETRY", True, (0, 0, 0))
                DISPLAY.blit(deathMessage, (24, 8))
            
            height = round(-(player.position.y - startingHeight)/DISPLAY.get_height())
    
            if jump and not dead:
                if player.jumps < player.max_jumps:
                    player.velocity.y = -flapForce
                    pygame.mixer.Sound.play(flapfx)
                    player.jumps += 1
            player.position.x += player.velocity.x*dt
            if player.position.x + player.currentSprite.get_size()[0] > 640:
                player.velocity.x = -abs(player.velocity.x)
                player.currentSprite = player.leftSprite
                rotOffset = 5
                player.jumps = 0  # Reset jump count when hitting right edge
            if player.position.x < 0:
                player.velocity.x = abs(player.velocity.x)
                player.currentSprite = player.rightSprite
                rotOffset = -5
                player.jumps = 0  # Reset jump count when hitting left edge
            player.position.y += player.velocity.y*dt
            player.velocity.y = clamp(player.velocity.y + player.acceleration*dt, -99999999999, 50)

            health -= 0.2*dt
            if health <= 0 and not dead:
                if "thick_skin" in acquired_talents:
                    # Remove thick skin talent
                    acquired_talents.remove("thick_skin")
                    health = 100  # Heal to full
                    pygame.mixer.Sound.play(upgradefx)  # Play sound effect
                else:
                    dead = True
                    pygame.mixer.Sound.play(deadfx)
                

            for bean in beans:
                if bean.position.y + camOffset + 90 > DISPLAY.get_height():
                    bean.position.y -= DISPLAY.get_height()*2
                    bean.position.x = random.randrange(0, DISPLAY.get_width() - bean.sprite.get_width())
                # Magnet effect: beans attract to player
                if "magnet" in acquired_talents:
                    dx = player.position.x - bean.position.x
                    dy = player.position.y - bean.position.y
                    distance = math.hypot(dx, dy)
                    if distance < 200:  # Only attract if within range
                        bean.position.x += dx * 0.05
                        bean.position.y += dy * 0.05
                if (checkCollisions(player.position.x, player.position.y, player.currentSprite.get_width(), player.currentSprite.get_height(), bean.position.x, bean.position.y, bean.sprite.get_width(), bean.sprite.get_height())):
                    player.jumps = 0
                    dead = False
                    pygame.mixer.Sound.play(beanfx)
                    beanCount += 1
                    health = 100
                    bean.position.y -= DISPLAY.get_height() - random.randrange(0, 200)
                    bean.position.x = random.randrange(0, DISPLAY.get_width() - bean.sprite.get_width())

            # Check if bean count reaches 10
            if beanCount >= 10:
                paused = True
                beanCount = 0
                pygame.mixer.Sound.play(upgradefx)
                # Select 3 random unique talents
                selected_cards = random.sample(talents, 3)


        
        if dead and clicked and checkCollisions(mouseX, mouseY, 3, 3, 4, 4, retry_button.get_width(), retry_button.get_height()):
            health = 100
            player.velocity.xy = 3, 0
            player.position.xy = 295, 100
            player.currentSprite = player.rightSprite
            player.jumps = 0
            player.max_jumps = 1
            player.can_double_jump = False
            player.acceleration = 0.1  # Reset to original value
            beanCount = 0
            height = 0
            flapForce = 3
            beanMultiplier = 5
            acquired_talents = []  # Clear acquired talents
            beans = []
            for i in range(5): beans.append(Bean())
            for bean in beans:
                bean.position.xy = random.randrange(0, DISPLAY.get_width() - bean.sprite.get_width()), beans.index(bean)*-200 - player.position.y
            pygame.mixer.Sound.play(upgradefx)
            dead = False         

        
        if not paused:
            bg[0].position = camOffset + round(player.position.y/DISPLAY.get_height())*DISPLAY.get_height()
            bg[1].position = bg[0].position + DISPLAY.get_height() 
            bg[2].position = bg[0].position - DISPLAY.get_height()
        else:
            # Paused state - card selection UI
            # Draw semi-transparent background
            overlay = pygame.Surface((640, 480))
            overlay.set_alpha(128)
            overlay.fill((0, 0, 0))
            DISPLAY.blit(overlay, (0, 0))
            
            # Draw 3 cards
            card_width = 150
            card_height = 200
            card_spacing = 20
            start_x = (640 - (card_width * 3 + card_spacing * 2)) // 2
            start_y = (480 - card_height) // 2
            
            for i, card in enumerate(selected_cards):
                card_x = start_x + i * (card_width + card_spacing)
                card_y = start_y
                
                # Check if mouse is hovering over card
                mouse_over = mouseX >= card_x and mouseX <= card_x + card_width and mouseY >= card_y and mouseY <= card_y + card_height
                
                # Draw card background
                pygame.draw.rect(DISPLAY, CARD_HOVER_COLOR if mouse_over else CARD_COLOR, (card_x, card_y, card_width, card_height), border_radius=10)
                
                # Draw card text
                name_text = font_small.render(card["name"], True, CARD_TEXT_COLOR)
                desc_text = font_20.render(card["description"], True, CARD_TEXT_COLOR)
                DISPLAY.blit(name_text, (card_x + card_width//2 - name_text.get_width()//2, card_y + 20))
                DISPLAY.blit(desc_text, (card_x + card_width//2 - desc_text.get_width()//2, card_y + 70))
                
                # Handle card selection
                if clicked and mouse_over:
                    acquired_talents.append(card["effect"])
                    paused = False
                    selected_cards = []
                    # Apply talent effect here
                    if card["effect"] == "double_jump":
                        player.max_jumps = 2
                        player.can_double_jump = True
                    elif card["effect"] == "magnet":
                        # Magnet effect is handled in bean loop
                        pass
                    elif card["effect"] == "thick_skin":
                        # Thick skin effect is handled in death logic
                        pass
                    elif card["effect"] == "feather":
                        # Implement feather logic later
                        player.acceleration *= 0.5
        
        pygame.display.update()
        pygame.time.delay(10)

if __name__ == "__main__":
    main()
