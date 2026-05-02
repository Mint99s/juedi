import pygame
import sys
import os

# 添加当前目录到Python路径，确保可以导入config
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import (
    TILE_SIZE, BLOCK_TYPES, BLOCK_PROPERTIES,
    WHITE, BLACK, RED, GREEN, BLUE, YELLOW, ORANGE, PURPLE, BROWN,
    GRAY, DARK_GRAY, GOLD, SILVER, CYAN, MAGENTA, SKY_BLUE, DARK_BROWN,
    MONSTER_TYPES
)

class AssetGenerator:
    def __init__(self):
        self.images = {}
        self.fonts = {}
        
    def generate_all(self):
        self.generate_block_images()
        self.generate_player_images()
        self.generate_monster_images()
        self.generate_ui_elements()
        self.generate_fonts()
        return self.images
    
    def generate_block_images(self):
        for block_type, properties in BLOCK_PROPERTIES.items():
            if block_type == BLOCK_TYPES['AIR']:
                continue
                
            image = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
            color = properties['color']
            
            if block_type == BLOCK_TYPES['GRASS']:
                pygame.draw.rect(image, BROWN, (0, 0, TILE_SIZE, TILE_SIZE))
                pygame.draw.rect(image, GREEN, (0, 0, TILE_SIZE, 8))
                for i in range(0, TILE_SIZE, 4):
                    pygame.draw.line(image, (0, 150, 0), (i, 0), (i, 12), 1)
                    
            elif block_type == BLOCK_TYPES['DIRT']:
                pygame.draw.rect(image, color, (0, 0, TILE_SIZE, TILE_SIZE))
                for i in range(10):
                    px = (i * 7 + 3) % TILE_SIZE
                    py = (i * 11 + 5) % TILE_SIZE
                    pygame.draw.circle(image, DARK_BROWN, (px, py), 2)
                    
            elif block_type == BLOCK_TYPES['STONE']:
                pygame.draw.rect(image, color, (0, 0, TILE_SIZE, TILE_SIZE))
                for i in range(5):
                    px = (i * 13 + 5) % TILE_SIZE
                    py = (i * 17 + 7) % TILE_SIZE
                    pygame.draw.rect(image, DARK_GRAY, (px, py, 6, 4))
                    
            elif block_type == BLOCK_TYPES['COAL']:
                pygame.draw.rect(image, GRAY, (0, 0, TILE_SIZE, TILE_SIZE))
                for i in range(8):
                    px = (i * 9 + 4) % 24 + 4
                    py = (i * 11 + 6) % 24 + 4
                    pygame.draw.circle(image, BLACK, (px, py), 3)
                    
            elif block_type == BLOCK_TYPES['IRON']:
                pygame.draw.rect(image, GRAY, (0, 0, TILE_SIZE, TILE_SIZE))
                for i in range(4):
                    px = (i * 16 + 8) % 24 + 4
                    py = (i * 12 + 8) % 24 + 4
                    pygame.draw.rect(image, SILVER, (px, py, 8, 6))
                    
            elif block_type == BLOCK_TYPES['GOLD']:
                pygame.draw.rect(image, GRAY, (0, 0, TILE_SIZE, TILE_SIZE))
                for i in range(3):
                    px = (i * 20 + 6) % 22 + 5
                    py = (i * 14 + 10) % 22 + 5
                    pygame.draw.rect(image, GOLD, (px, py, 10, 8))
                    
            elif block_type == BLOCK_TYPES['DIAMOND']:
                pygame.draw.rect(image, GRAY, (0, 0, TILE_SIZE, TILE_SIZE))
                points = [(16, 4), (24, 16), (16, 28), (8, 16)]
                pygame.draw.polygon(image, CYAN, points)
                pygame.draw.polygon(image, (100, 255, 255), points, 2)
                
            elif block_type == BLOCK_TYPES['FUEL']:
                pygame.draw.rect(image, BROWN, (0, 0, TILE_SIZE, TILE_SIZE))
                pygame.draw.ellipse(image, ORANGE, (8, 4, 16, 12))
                pygame.draw.ellipse(image, YELLOW, (10, 6, 12, 8))
                pygame.draw.ellipse(image, WHITE, (12, 8, 8, 4))
                
            elif block_type == BLOCK_TYPES['LAVA']:
                pygame.draw.rect(image, RED, (0, 0, TILE_SIZE, TILE_SIZE))
                for i in range(3):
                    px = (i * 12 + 4) % 24 + 4
                    py = (i * 10 + 8) % 24 + 4
                    pygame.draw.circle(image, ORANGE, (px, py), 4)
                    
            elif block_type == BLOCK_TYPES['FALLING_ROCK']:
                pygame.draw.rect(image, DARK_GRAY, (0, 0, TILE_SIZE, TILE_SIZE))
                pygame.draw.rect(image, GRAY, (2, 2, TILE_SIZE-4, TILE_SIZE-4))
                for i in range(3):
                    px = (i * 10 + 6) % 20 + 6
                    py = (i * 8 + 10) % 20 + 6
                    pygame.draw.line(image, BLACK, (px-2, py-2), (px+2, py+2), 2)
                    
            elif block_type == BLOCK_TYPES['BEDROCK']:
                pygame.draw.rect(image, BLACK, (0, 0, TILE_SIZE, TILE_SIZE))
                for i in range(5):
                    px = (i * 7 + 3) % 28 + 2
                    py = (i * 13 + 5) % 28 + 2
                    pygame.draw.rect(image, DARK_GRAY, (px, py, 4, 3))
            
            else:
                pygame.draw.rect(image, color, (0, 0, TILE_SIZE, TILE_SIZE))
                
            pygame.draw.rect(image, BLACK, (0, 0, TILE_SIZE, TILE_SIZE), 1)
            self.images[f'block_{block_type}'] = image
            
    def generate_player_images(self):
        player_size = TILE_SIZE - 4
        
        body_color = (50, 150, 200)
        body_dark = (30, 100, 150)
        skin_color = (255, 220, 180)
        skin_dark = (220, 180, 140)
        hat_color = (200, 150, 100)
        hat_dark = (150, 100, 60)
        pants_color = (80, 80, 150)
        pants_dark = (60, 60, 120)
        
        for anim_frame in ['idle', 'walk_1', 'walk_2', 'jump', 'hurt']:
            image = pygame.Surface((player_size, player_size), pygame.SRCALPHA)
            
            leg_offset_1 = 0
            leg_offset_2 = 0
            body_offset_y = 0
            arm_offset = 0
            
            if anim_frame == 'walk_1':
                leg_offset_1 = -2
                leg_offset_2 = 2
                body_offset_y = -1
            elif anim_frame == 'walk_2':
                leg_offset_1 = 2
                leg_offset_2 = -2
                body_offset_y = -1
            elif anim_frame == 'jump':
                body_offset_y = -3
                leg_offset_1 = -1
                leg_offset_2 = -1
            elif anim_frame == 'hurt':
                body_offset_y = 0
                
            pygame.draw.rect(image, pants_color, (6 + leg_offset_1, 24, 6, 6))
            pygame.draw.rect(image, pants_dark, (6 + leg_offset_1, 24, 6, 2))
            pygame.draw.rect(image, pants_color, (16 + leg_offset_2, 24, 6, 6))
            pygame.draw.rect(image, pants_dark, (16 + leg_offset_2, 24, 6, 2))
            
            pygame.draw.rect(image, body_color, (4, 10 + body_offset_y, 20, 14))
            pygame.draw.rect(image, body_dark, (4, 10 + body_offset_y, 20, 2))
            pygame.draw.line(image, body_dark, (14, 12 + body_offset_y), (14, 22 + body_offset_y), 1)
            
            pygame.draw.ellipse(image, skin_color, (7, 2 + body_offset_y, 14, 12))
            pygame.draw.ellipse(image, skin_dark, (7, 12 + body_offset_y, 14, 2))
            
            eye_x_1 = 10
            eye_x_2 = 18
            if anim_frame == 'hurt':
                pygame.draw.line(image, BLACK, (eye_x_1 - 2, 5 + body_offset_y), (eye_x_1 + 2, 9 + body_offset_y), 2)
                pygame.draw.line(image, BLACK, (eye_x_1 + 2, 5 + body_offset_y), (eye_x_1 - 2, 9 + body_offset_y), 2)
                pygame.draw.line(image, BLACK, (eye_x_2 - 2, 5 + body_offset_y), (eye_x_2 + 2, 9 + body_offset_y), 2)
                pygame.draw.line(image, BLACK, (eye_x_2 + 2, 5 + body_offset_y), (eye_x_2 - 2, 9 + body_offset_y), 2)
            else:
                pygame.draw.circle(image, (50, 50, 80), (eye_x_1, 7 + body_offset_y), 2)
                pygame.draw.circle(image, (255, 255, 255), (eye_x_1 - 1, 6 + body_offset_y), 1)
                pygame.draw.circle(image, (50, 50, 80), (eye_x_2, 7 + body_offset_y), 2)
                pygame.draw.circle(image, (255, 255, 255), (eye_x_2 - 1, 6 + body_offset_y), 1)
                
            pygame.draw.ellipse(image, hat_color, (5, 0 + body_offset_y, 18, 6))
            pygame.draw.ellipse(image, hat_dark, (5, 4 + body_offset_y, 18, 2))
            pygame.draw.rect(image, hat_color, (7, -2 + body_offset_y, 14, 4))
            
            if anim_frame == 'hurt':
                hurt_overlay = pygame.Surface((player_size, player_size), pygame.SRCALPHA)
                hurt_overlay.fill((255, 0, 0, 80))
                image.blit(hurt_overlay, (0, 0))
                
            self.images[f'player_{anim_frame}'] = image
            
        pickaxe_colors = [
            {'name': 'wood', 'handle': (150, 100, 50), 'head': (139, 69, 19)},
            {'name': 'stone', 'handle': (150, 100, 50), 'head': (128, 128, 128)},
            {'name': 'iron', 'handle': (150, 100, 50), 'head': (192, 192, 192)},
            {'name': 'gold', 'handle': (150, 100, 50), 'head': (255, 215, 0)},
            {'name': 'diamond', 'handle': (150, 100, 50), 'head': (0, 255, 255)}
        ]
        
        for i, pickaxe in enumerate(pickaxe_colors):
            for anim_frame in ['idle', 'swing_1', 'swing_2']:
                base_image = self.images.get(f'player_idle', image).copy()
                pickaxe_surface = pygame.Surface((player_size + 10, player_size), pygame.SRCALPHA)
                
                handle_color = pickaxe['handle']
                head_color = pickaxe['head']
                
                angle = 0
                offset_x = 24
                offset_y = 8
                
                if anim_frame == 'swing_1':
                    angle = 30
                    offset_y = 4
                elif anim_frame == 'swing_2':
                    angle = -20
                    offset_y = 12
                    
                temp_surface = pygame.Surface((40, 20), pygame.SRCALPHA)
                
                pygame.draw.rect(temp_surface, handle_color, (0, 6, 20, 4))
                pygame.draw.rect(temp_surface, head_color, (16, 2, 12, 12))
                pygame.draw.rect(temp_surface, (min(255, head_color[0] + 40), min(255, head_color[1] + 40), min(255, head_color[2] + 40)), (18, 4, 8, 3))
                
                if angle != 0:
                    temp_surface = pygame.transform.rotate(temp_surface, angle)
                
                pickaxe_surface.blit(temp_surface, (offset_x, offset_y))
                
                base_image.blit(pickaxe_surface, (-5, 0))
                
                self.images[f'player_{pickaxe["name"]}_mining_{anim_frame}'] = base_image
                
        self.images['player'] = self.images['player_idle']
        self.images['player_mining'] = self.images.get('player_wood_mining_idle', self.images['player_idle'])
        
    def generate_monster_images(self):
        for monster_id, properties in MONSTER_TYPES.items():
            color = properties['color']
            size = TILE_SIZE - 4
            
            if monster_id == 'bat':
                image = pygame.Surface((size, size), pygame.SRCALPHA)
                pygame.draw.ellipse(image, color, (4, 8, 20, 12))
                pygame.draw.polygon(image, (100, 0, 100), [(2, 12), (8, 8), (8, 16)])
                pygame.draw.polygon(image, (100, 0, 100), [(26, 12), (20, 8), (20, 16)])
                pygame.draw.circle(image, RED, (10, 12), 2)
                pygame.draw.circle(image, RED, (18, 12), 2)
                
            elif monster_id == 'worm':
                image = pygame.Surface((size, size), pygame.SRCALPHA)
                for i in range(4):
                    px = 4 + i * 6
                    py = 8 + (i % 2) * 4
                    pygame.draw.ellipse(image, color, (px, py, 8, 12))
                pygame.draw.circle(image, BLACK, (6, 10), 2)
                pygame.draw.circle(image, BLACK, (10, 10), 2)
                
            elif monster_id == 'golem':
                image = pygame.Surface((size, size), pygame.SRCALPHA)
                pygame.draw.rect(image, color, (6, 8, 16, 16))
                pygame.draw.rect(image, (80, 80, 80), (8, 2, 12, 10))
                pygame.draw.rect(image, ORANGE, (10, 4, 3, 4))
                pygame.draw.rect(image, ORANGE, (15, 4, 3, 4))
                pygame.draw.rect(image, color, (2, 12, 4, 8))
                pygame.draw.rect(image, color, (22, 12, 4, 8))
                
            else:
                image = pygame.Surface((size, size), pygame.SRCALPHA)
                pygame.draw.ellipse(image, color, (4, 4, 20, 20))
                pygame.draw.circle(image, WHITE, (10, 12), 3)
                pygame.draw.circle(image, WHITE, (18, 12), 3)
                pygame.draw.circle(image, BLACK, (10, 12), 1)
                pygame.draw.circle(image, BLACK, (18, 12), 1)
                
            self.images[f'monster_{monster_id}'] = image
            
    def generate_ui_elements(self):
        button_width = 150
        button_height = 40
        
        for i in range(3):
            if i == 0:
                top_color = (120, 120, 130)
                bottom_color = (80, 80, 90)
                border_color = (150, 150, 160)
            elif i == 1:
                top_color = (140, 140, 150)
                bottom_color = (100, 100, 110)
                border_color = (170, 170, 180)
            else:
                top_color = (60, 120, 60)
                bottom_color = (40, 80, 40)
                border_color = (100, 180, 100)
                
            image = pygame.Surface((button_width, button_height), pygame.SRCALPHA)
            
            for y in range(button_height):
                ratio = y / button_height
                r = int(top_color[0] * (1 - ratio) + bottom_color[0] * ratio)
                g = int(top_color[1] * (1 - ratio) + bottom_color[1] * ratio)
                b = int(top_color[2] * (1 - ratio) + bottom_color[2] * ratio)
                pygame.draw.line(image, (r, g, b), (5, y), (button_width - 5, y))
                
            pygame.draw.rect(image, border_color, (0, 0, button_width, button_height), 2, border_radius=8)
            
            highlight = pygame.Surface((button_width - 10, 5), pygame.SRCALPHA)
            highlight.fill((255, 255, 255, 50))
            image.blit(highlight, (5, 5))
            
            self.images[f'button_{i}'] = image
            
        panel_width = 300
        panel_height = 400
        image = pygame.Surface((panel_width, panel_height), pygame.SRCALPHA)
        
        for y in range(panel_height):
            ratio = y / panel_height
            r = int(60 * (1 - ratio) + 40 * ratio)
            g = int(65 * (1 - ratio) + 45 * ratio)
            b = int(80 * (1 - ratio) + 60 * ratio)
            pygame.draw.line(image, (r, g, b), (0, y), (panel_width, y))
            
        pygame.draw.rect(image, (100, 100, 120), (0, 0, panel_width, panel_height), 3, border_radius=12)
        
        for i in range(4):
            pygame.draw.line(image, (150, 150, 170), (10 + i * 10, 10), (10 + i * 10, 25), 2)
            pygame.draw.line(image, (150, 150, 170), (panel_width - 10 - i * 10, 10), (panel_width - 10 - i * 10, 25), 2)
            
        self.images['panel'] = image
        
        for slot_type in ['normal', 'highlight', 'selected']:
            slot_size = 50
            image = pygame.Surface((slot_size, slot_size), pygame.SRCALPHA)
            
            if slot_type == 'normal':
                for y in range(slot_size):
                    ratio = y / slot_size
                    r = int(70 * (1 - ratio) + 50 * ratio)
                    g = int(70 * (1 - ratio) + 50 * ratio)
                    b = int(80 * (1 - ratio) + 60 * ratio)
                    pygame.draw.line(image, (r, g, b), (2, y), (slot_size - 2, y))
                border_color = (100, 100, 120)
            elif slot_type == 'highlight':
                for y in range(slot_size):
                    ratio = y / slot_size
                    r = int(90 * (1 - ratio) + 70 * ratio)
                    g = int(90 * (1 - ratio) + 70 * ratio)
                    b = int(120 * (1 - ratio) + 100 * ratio)
                    pygame.draw.line(image, (r, g, b), (2, y), (slot_size - 2, y))
                border_color = (150, 150, 200)
            else:
                for y in range(slot_size):
                    ratio = y / slot_size
                    r = int(100 * (1 - ratio) + 80 * ratio)
                    g = int(150 * (1 - ratio) + 120 * ratio)
                    b = int(100 * (1 - ratio) + 80 * ratio)
                    pygame.draw.line(image, (r, g, b), (2, y), (slot_size - 2, y))
                border_color = (200, 220, 100)
                
            pygame.draw.rect(image, border_color, (0, 0, slot_size, slot_size), 2, border_radius=8)
            
            highlight = pygame.Surface((slot_size - 10, 4), pygame.SRCALPHA)
            highlight.fill((255, 255, 255, 40))
            image.blit(highlight, (5, 5))
            
            self.images[f'inventory_slot_{slot_type}'] = image
            
        bar_width = 220
        bar_height = 24
        
        image = pygame.Surface((bar_width, bar_height), pygame.SRCALPHA)
        
        for y in range(bar_height):
            ratio = y / bar_height
            r = int(60 * (1 - ratio) + 40 * ratio)
            g = int(60 * (1 - ratio) + 40 * ratio)
            b = int(70 * (1 - ratio) + 50 * ratio)
            pygame.draw.line(image, (r, g, b), (1, y), (bar_width - 1, y))
            
        pygame.draw.rect(image, (80, 80, 100), (0, 0, bar_width, bar_height), 2, border_radius=10)
        
        self.images['bar_background'] = image
        
        for bar_type, colors in [
            ('health', {'top': (100, 200, 100), 'bottom': (50, 150, 50), 'glow': (150, 255, 150)}),
            ('stamina', {'top': (255, 220, 100), 'bottom': (200, 170, 50), 'glow': (255, 255, 150)}),
            ('fuel', {'top': (255, 180, 100), 'bottom': (200, 130, 50), 'glow': (255, 220, 150)})
        ]:
            image = pygame.Surface((bar_width - 8, bar_height - 8), pygame.SRCALPHA)
            
            for y in range(bar_height - 8):
                ratio = y / (bar_height - 8)
                r = int(colors['top'][0] * (1 - ratio) + colors['bottom'][0] * ratio)
                g = int(colors['top'][1] * (1 - ratio) + colors['bottom'][1] * ratio)
                b = int(colors['top'][2] * (1 - ratio) + colors['bottom'][2] * ratio)
                pygame.draw.line(image, (r, g, b), (0, y), (bar_width - 8, y))
                
            highlight = pygame.Surface((bar_width - 12, 4), pygame.SRCALPHA)
            highlight.fill((colors['glow'][0], colors['glow'][1], colors['glow'][2], 100))
            image.blit(highlight, (2, 2))
            
            self.images[f'bar_{bar_type}'] = image
            
        icon_size = 24
        
        heart_icon = pygame.Surface((icon_size, icon_size), pygame.SRCALPHA)
        pygame.draw.polygon(heart_icon, (200, 50, 50), [
            (12, 8), (8, 4), (4, 8), (4, 12), (12, 20), (20, 12), (20, 8), (16, 4)
        ])
        pygame.draw.polygon(heart_icon, (255, 100, 100), [
            (12, 8), (9, 5), (6, 8), (6, 11), (12, 17), (18, 11), (18, 8), (15, 5)
        ])
        self.images['icon_heart'] = heart_icon
        
        stamina_icon = pygame.Surface((icon_size, icon_size), pygame.SRCALPHA)
        pygame.draw.ellipse(stamina_icon, (220, 200, 50), (4, 4, 16, 16))
        pygame.draw.ellipse(stamina_icon, (255, 255, 100), (6, 6, 12, 12))
        pygame.draw.ellipse(stamina_icon, (255, 255, 200), (8, 8, 8, 4))
        self.images['icon_stamina'] = stamina_icon
        
        fuel_icon = pygame.Surface((icon_size, icon_size), pygame.SRCALPHA)
        pygame.draw.rect(fuel_icon, (150, 100, 50), (8, 6, 8, 16))
        pygame.draw.rect(fuel_icon, (255, 150, 50), (10, 8, 4, 12))
        pygame.draw.ellipse(fuel_icon, (255, 200, 100), (6, 2, 12, 8))
        self.images['icon_fuel'] = fuel_icon
        
        gold_icon = pygame.Surface((icon_size, icon_size), pygame.SRCALPHA)
        pygame.draw.ellipse(gold_icon, (200, 170, 0), (4, 4, 16, 16))
        pygame.draw.ellipse(gold_icon, (255, 220, 50), (6, 6, 12, 12))
        pygame.draw.ellipse(gold_icon, (255, 255, 150), (8, 8, 6, 4))
        pygame.draw.rect(gold_icon, (255, 220, 50), (10, 6, 4, 12))
        self.images['icon_gold'] = gold_icon
        
    def generate_fonts(self):
        pygame.font.init()
        
        chinese_fonts = [
            'microsoftyahei',
            'msyh',
            'simhei',
            'simsun',
            'notosanscjksc',
            'notosanssc',
            'arialunicodems',
            'pmingliu',
            'mingliu',
            'kaiu'
        ]
        
        font_sizes = {
            'small': 16,
            'medium': 20,
            'large': 28,
            'title': 42
        }
        
        for size_name, size in font_sizes.items():
            font_loaded = False
            
            for font_name in chinese_fonts:
                try:
                    self.fonts[size_name] = pygame.font.SysFont(font_name, size, bold=False)
                    test_render = self.fonts[size_name].render("测试中文", True, (255, 255, 255))
                    font_loaded = True
                    break
                except:
                    continue
                    
            if not font_loaded:
                try:
                    self.fonts[size_name] = pygame.font.Font(None, size)
                except:
                    self.fonts[size_name] = pygame.font.SysFont('arial', size)
                    
        if 'title' not in self.fonts:
            self.fonts['title'] = self.fonts.get('large', pygame.font.SysFont('arial', 36))
            
    def render_text(self, text, size='medium', color=WHITE):
        if size not in self.fonts:
            size = 'medium'
        return self.fonts[size].render(text, True, color)
    
    def get_image(self, name):
        return self.images.get(name)

_assets = None

def get_assets():
    global _assets
    if _assets is None:
        _assets = AssetGenerator()
        _assets.generate_all()
    return _assets
