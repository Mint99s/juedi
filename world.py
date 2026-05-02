import pygame
import random
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import (
    MAP_WIDTH, MAP_HEIGHT, TILE_SIZE, SURFACE_LAYERS,
    BLOCK_TYPES, BLOCK_PROPERTIES, ORE_SPAWN_RATES,
    LAVA_SPAWN_RATE, LAVA_MIN_DEPTH, FALLING_ROCK_CHANCE,
    FALLING_ROCK_MIN_DEPTH, CAVE_CHANCE, CAMERA_OFFSET_X,
    CAMERA_OFFSET_Y, SCREEN_WIDTH, SCREEN_HEIGHT
)
from assets import get_assets

class World:
    def __init__(self, width=MAP_WIDTH, height=MAP_HEIGHT):
        self.width = width
        self.height = height
        self.tiles = [[0 for _ in range(height)] for _ in range(width)]
        self.falling_rocks = []
        self.assets = get_assets()
        
        self.generate_world()
        
    def generate_world(self):
        for x in range(self.width):
            for y in range(self.height):
                if y >= self.height - 3:
                    self.tiles[x][y] = BLOCK_TYPES['BEDROCK']
                elif y < SURFACE_LAYERS - 1:
                    self.tiles[x][y] = BLOCK_TYPES['AIR']
                elif y == SURFACE_LAYERS - 1:
                    self.tiles[x][y] = BLOCK_TYPES['GRASS']
                else:
                    self.tiles[x][y] = BLOCK_TYPES['DIRT']
                    
        for y in range(SURFACE_LAYERS + 5, self.height - 5):
            for x in range(self.width):
                if random.random() < 0.4:
                    self.tiles[x][y] = BLOCK_TYPES['STONE']
                    
        for y in range(SURFACE_LAYERS + 10, self.height - 10):
            for x in range(1, self.width - 1):
                if random.random() < CAVE_CHANCE:
                    cave_size = random.randint(2, 6)
                    for dx in range(-cave_size, cave_size + 1):
                        for dy in range(-cave_size // 2, cave_size // 2 + 1):
                            nx = x + dx
                            ny = y + dy
                            if 0 <= nx < self.width and 0 <= ny < self.height - 3:
                                if random.random() < 0.7:
                                    self.tiles[nx][ny] = BLOCK_TYPES['AIR']
                                    
        for ore_name, ore_config in ORE_SPAWN_RATES.items():
            min_depth = ore_config['min_depth']
            max_depth = ore_config['max_depth']
            chance = ore_config['chance']
            
            for y in range(SURFACE_LAYERS + min_depth, min(SURFACE_LAYERS + max_depth, self.height - 5)):
                for x in range(self.width):
                    if self.tiles[x][y] != BLOCK_TYPES['AIR'] and self.tiles[x][y] != BLOCK_TYPES['BEDROCK']:
                        if random.random() < chance:
                            ore_block = BLOCK_TYPES[ore_name]
                            vein_size = random.randint(1, 4)
                            for i in range(vein_size):
                                nx = x + random.randint(-1, 1)
                                ny = y + random.randint(-1, 1)
                                if 0 <= nx < self.width and 0 <= ny < self.height - 3:
                                    if self.tiles[nx][ny] != BLOCK_TYPES['AIR'] and self.tiles[nx][ny] != BLOCK_TYPES['BEDROCK']:
                                        self.tiles[nx][ny] = ore_block
                                        
        for y in range(SURFACE_LAYERS + LAVA_MIN_DEPTH, self.height - 5):
            for x in range(self.width):
                if random.random() < LAVA_SPAWN_RATE:
                    self.tiles[x][y] = BLOCK_TYPES['LAVA']
                    if y + 1 < self.height - 3 and random.random() < 0.5:
                        self.tiles[x][y + 1] = BLOCK_TYPES['LAVA']
                        
        for y in range(SURFACE_LAYERS + FALLING_ROCK_MIN_DEPTH, self.height - 10):
            for x in range(self.width):
                if self.tiles[x][y] == BLOCK_TYPES['STONE']:
                    if random.random() < FALLING_ROCK_CHANCE:
                        self.tiles[x][y] = BLOCK_TYPES['FALLING_ROCK']
                        
    def get_block(self, x, y):
        if 0 <= x < self.width and 0 <= y < self.height:
            return self.tiles[x][y]
        return BLOCK_TYPES['BEDROCK']
        
    def set_block(self, x, y, block_type):
        if 0 <= x < self.width and 0 <= y < self.height:
            if self.tiles[x][y] != BLOCK_TYPES['BEDROCK']:
                self.tiles[x][y] = block_type
                return True
        return False
        
    def is_solid(self, x, y):
        block_type = self.get_block(x, y)
        return block_type != BLOCK_TYPES['AIR'] and block_type != BLOCK_TYPES['LAVA']
        
    def update_falling_rocks(self, player):
        for y in range(self.height - 2, -1, -1):
            for x in range(self.width):
                if self.tiles[x][y] == BLOCK_TYPES['FALLING_ROCK']:
                    if y + 1 < self.height and self.tiles[x][y + 1] == BLOCK_TYPES['AIR']:
                        if int(player.x) == x and int(player.y) == y + 1:
                            player.take_damage(15)
                        else:
                            self.tiles[x][y + 1] = BLOCK_TYPES['FALLING_ROCK']
                            self.tiles[x][y] = BLOCK_TYPES['AIR']
                            
    def render(self, surface, camera_x, camera_y):
        start_x = max(0, int(camera_x // TILE_SIZE) - 1)
        end_x = min(self.width, int((camera_x + SCREEN_WIDTH) // TILE_SIZE) + 2)
        start_y = max(0, int(camera_y // TILE_SIZE) - 1)
        end_y = min(self.height, int((camera_y + SCREEN_HEIGHT) // TILE_SIZE) + 2)
        
        for x in range(start_x, end_x):
            for y in range(start_y, end_y):
                block_type = self.tiles[x][y]
                
                if block_type == BLOCK_TYPES['AIR']:
                    depth_factor = min(1.0, y / 50)
                    sky_color = (
                        int(135 * (1 - depth_factor) + 50 * depth_factor),
                        int(206 * (1 - depth_factor) + 50 * depth_factor),
                        int(235 * (1 - depth_factor) + 80 * depth_factor)
                    )
                    screen_rect = pygame.Rect(
                        x * TILE_SIZE - camera_x,
                        y * TILE_SIZE - camera_y,
                        TILE_SIZE,
                        TILE_SIZE
                    )
                    pygame.draw.rect(surface, sky_color, screen_rect)
                    continue
                    
                block_image = self.assets.get_image(f'block_{block_type}')
                
                if block_image:
                    screen_x = x * TILE_SIZE - camera_x
                    screen_y = y * TILE_SIZE - camera_y
                    surface.blit(block_image, (screen_x, screen_y))
                else:
                    properties = BLOCK_PROPERTIES.get(block_type, {})
                    color = properties.get('color', (128, 128, 128))
                    screen_rect = pygame.Rect(
                        x * TILE_SIZE - camera_x,
                        y * TILE_SIZE - camera_y,
                        TILE_SIZE,
                        TILE_SIZE
                    )
                    pygame.draw.rect(surface, color, screen_rect)
                    pygame.draw.rect(surface, (0, 0, 0), screen_rect, 1)
                    
    def get_camera_position(self, player):
        target_x = player.pixel_x - CAMERA_OFFSET_X
        target_y = player.pixel_y - CAMERA_OFFSET_Y
        
        max_x = self.width * TILE_SIZE - SCREEN_WIDTH
        max_y = self.height * TILE_SIZE - SCREEN_HEIGHT
        
        camera_x = max(0, min(target_x, max_x))
        camera_y = max(0, min(target_y, max_y))
        
        return camera_x, camera_y
