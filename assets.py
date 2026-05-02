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
        
        image = pygame.Surface((player_size, player_size), pygame.SRCALPHA)
        
        pygame.draw.rect(image, (50, 150, 200), (4, 10, 20, 14))
        
        pygame.draw.ellipse(image, (255, 220, 180), (7, 2, 14, 12))
        
        pygame.draw.circle(image, BLACK, (11, 7), 2)
        pygame.draw.circle(image, BLACK, (17, 7), 2)
        
        pygame.draw.ellipse(image, (200, 150, 100), (5, 0, 18, 6))
        
        pygame.draw.rect(image, (80, 80, 150), (6, 24, 6, 6))
        pygame.draw.rect(image, (80, 80, 150), (16, 24, 6, 6))
        
        self.images['player'] = image
        
        image_mining = image.copy()
        pygame.draw.rect(image_mining, (150, 100, 50), (24, 8, 8, 4))
        pygame.draw.rect(image_mining, (100, 100, 100), (28, 4, 4, 8))
        self.images['player_mining'] = image_mining
        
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
                bg_color = (100, 100, 100)
                border_color = (70, 70, 70)
            elif i == 1:
                bg_color = (120, 120, 120)
                border_color = (90, 90, 90)
            else:
                bg_color = (80, 80, 80)
                border_color = (50, 50, 50)
                
            image = pygame.Surface((button_width, button_height), pygame.SRCALPHA)
            pygame.draw.rect(image, bg_color, (0, 0, button_width, button_height), border_radius=5)
            pygame.draw.rect(image, border_color, (0, 0, button_width, button_height), 3, border_radius=5)
            self.images[f'button_{i}'] = image
            
        panel_width = 300
        panel_height = 400
        image = pygame.Surface((panel_width, panel_height), pygame.SRCALPHA)
        pygame.draw.rect(image, (50, 50, 60), (0, 0, panel_width, panel_height), border_radius=10)
        pygame.draw.rect(image, (80, 80, 90), (0, 0, panel_width, panel_height), 3, border_radius=10)
        self.images['panel'] = image
        
        slot_size = 40
        image = pygame.Surface((slot_size, slot_size), pygame.SRCALPHA)
        pygame.draw.rect(image, (60, 60, 70), (0, 0, slot_size, slot_size), border_radius=5)
        pygame.draw.rect(image, (90, 90, 100), (0, 0, slot_size, slot_size), 2, border_radius=5)
        self.images['inventory_slot'] = image
        
        bar_width = 200
        bar_height = 20
        
        image = pygame.Surface((bar_width, bar_height), pygame.SRCALPHA)
        pygame.draw.rect(image, (80, 80, 80), (0, 0, bar_width, bar_height), border_radius=5)
        pygame.draw.rect(image, (50, 50, 50), (0, 0, bar_width, bar_height), 2, border_radius=5)
        self.images['bar_background'] = image
        
        image = pygame.Surface((bar_width, bar_height), pygame.SRCALPHA)
        pygame.draw.rect(image, GREEN, (0, 0, bar_width, bar_height), border_radius=5)
        self.images['health_bar'] = image
        
        image = pygame.Surface((bar_width, bar_height), pygame.SRCALPHA)
        pygame.draw.rect(image, YELLOW, (0, 0, bar_width, bar_height), border_radius=5)
        self.images['stamina_bar'] = image
        
        image = pygame.Surface((bar_width, bar_height), pygame.SRCALPHA)
        pygame.draw.rect(image, ORANGE, (0, 0, bar_width, bar_height), border_radius=5)
        self.images['fuel_bar'] = image
        
    def generate_fonts(self):
        pygame.font.init()
        try:
            self.fonts['small'] = pygame.font.Font(None, 16)
            self.fonts['medium'] = pygame.font.Font(None, 24)
            self.fonts['large'] = pygame.font.Font(None, 36)
            self.fonts['title'] = pygame.font.Font(None, 48)
        except:
            self.fonts['small'] = pygame.font.SysFont('arial', 16)
            self.fonts['medium'] = pygame.font.SysFont('arial', 24)
            self.fonts['large'] = pygame.font.SysFont('arial', 36)
            self.fonts['title'] = pygame.font.SysFont('arial', 48)
            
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
