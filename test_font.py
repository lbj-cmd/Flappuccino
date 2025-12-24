import pygame
pygame.init()

# 测试系统字体
sys_fonts = pygame.font.get_fonts()
print("可用系统字体:")
for font in sys_fonts[:10]:  # 只显示前10个
    print(f"- {font}")

# 测试项目中的字体
print("\n测试项目字体:")
try:
    font = pygame.font.Font('data/fonts/font.otf', 24)
    print(f"字体加载成功: {font}")
    text = font.render('测试中文', True, (255, 255, 255))
    if text:
        print("中文渲染成功!")
        print(f"渲染后的文本尺寸: {text.get_size()}")
    else:
        print("中文渲染失败!")
except Exception as e:
    print(f"字体加载失败: {e}")

# 测试系统中文
print("\n测试系统中文字体:")
chinese_fonts = [font for font in sys_fonts if 'sim' in font.lower() or 'msyh' in font.lower() or 'kai' in font.lower() or 'hei' in font.lower()]
for font in chinese_fonts:
    try:
        font_obj = pygame.font.SysFont(font, 24)
        text = font_obj.render('测试中文', True, (255, 255, 255))
        if text:
            print(f"- {font}: 中文渲染成功!")
        else:
            print(f"- {font}: 中文渲染失败!")
    except:
        pass