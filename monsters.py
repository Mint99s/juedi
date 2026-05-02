import pygame
import random
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import (
    TILE_SIZE, BLOCK_TYPES, MONSTER_TYPES, MONSTER_SPAWN_RATE,
    MONSTER_MIN_DEPTH, SURFACE_LAYERS, WHITE, RED
)
from assets import get_assets

class Monster:
    def __init__(self, monster_type, x, y):
        self.type = monster_type
        self.config = MONSTER_TYPES.get(monster_type, MONSTER_TYPES['bat'])
        
        self.x = x
        self.y = y
        self.pixel_x = x * TILE_SIZE
        self.pixel_y = y * TILE_SIZE
        
        self.health = self.config['health']
        self.max_health = self.config['health']
        self.damage = self.config['damage']
        self.speed = self.config['speed']
        self.value = self.config['value']
        
        self.assets = get_assets()
        self.move_timer = 0
        self.move_interval = 60 / self.speed if self.speed > 0 else 60
        self.direction = random.choice([-1, 1])
        
    def update(self, world, player, dt):
        self.move_timer += dt
        
        if self.move_timer >= self.move_interval:
            self.move_timer = 0
            
            player_tile_x = int(player.x)
            player_tile_y = int(player.y)
            monster_tile_x = int(self.x)
            monster_tile_y = int(self.y)
            
            distance_x = player_tile_x - monster_tile_x
            distance_y = player_tile_y - monster_tile_y
            distance = (distance_x ** 2 + distance_y ** 2) ** 0.5
            
            if distance < 8:
                if abs(distance_x) > abs(distance_y):
                    dx = 1 if distance_x > 0 else -1
                    dy = 0
                else:
                    dx = 0
                    dy = 1 if distance_y > 0 else -1
                    
                new_x = self.x + dx
                new_y = self.y + dy
                
                if self.can_move_to(new_x, new_y, world):
                    self.x = new_x
                    self.y = new_y
                    self.pixel_x = self.x * TILE_SIZE
                    self.pixel_y = self.y * TILE_SIZE
                    self.direction = dx if dx != 0 else self.direction
                    
                    if int(self.x) == int(player.x) and int(self.y) == int(player.y):
                        player.take_damage(self.damage)
                        self.x -= dx
                        self.y -= dy
                        self.pixel_x = self.x * TILE_SIZE
                        self.pixel_y = self.y * TILE_SIZE
            else:
                if random.random() < 0.3:
                    self.direction = random.choice([-1, 1])
                    
                dx = self.direction
                dy = random.choice([-1, 0, 1])
                
                new_x = self.x + dx
                new_y = self.y + dy
                
                if self.can_move_to(new_x, new_y, world):
                    self.x = new_x
                    self.y = new_y
                    self.pixel_x = self.x * TILE_SIZE
                    self.pixel_y = self.y * TILE_SIZE
                    
    def can_move_to(self, x, y, world):
        if x < 0 or x >= world.width or y < 0 or y >= world.height:
            return False
            
        block_type = world.get_block(int(x), int(y))
        return block_type == BLOCK_TYPES['AIR']
        
    def take_damage(self, amount):
        self.health -= amount
        return self.health <= 0
        
    def render(self, surface, camera_x, camera_y):
        screen_x = self.pixel_x - camera_x
        screen_y = self.pixel_y - camera_y
        
        monster_image = self.assets.get_image(f'monster_{self.type}')
        
        if monster_image:
            if self.direction < 0:
                monster_image = pygame.transform.flip(monster_image, True, False)
            surface.blit(monster_image, (screen_x + 2, screen_y + 2))
        else:
            color = self.config['color']
            pygame.draw.ellipse(surface, color, (screen_x + 4, screen_y + 4, TILE_SIZE - 8, TILE_SIZE - 8))
            pygame.draw.circle(surface, RED, (screen_x + 10, screen_y + 12), 2)
            pygame.draw.circle(surface, RED, (screen_x + 22, screen_y + 12), 2)
            
        if self.health < self.max_health:
            bar_width = TILE_SIZE
            bar_height = 4
            bar_x = screen_x
            bar_y = screen_y - 6
            
            health_ratio = self.health / self.max_health
            
            pygame.draw.rect(surface, (100, 100, 100), (bar_x, bar_y, bar_width, bar_height))
            pygame.draw.rect(surface, RED, (bar_x, bar_y, int(bar_width * health_ratio), bar_height))
            pygame.draw.rect(surface, (50, 50, 50), (bar_x, bar_y, bar_width, bar_height), 1)
            
class MonsterManager:
    def __init__(self):
        self.monsters = []
        self.assets = get_assets()
        
    def spawn_monsters(self, world):
        monster_types_list = list(MONSTER_TYPES.keys())
        
        for y in range(SURFACE_LAYERS + MONSTER_MIN_DEPTH, world.height - 10):
            for x in range(world.width):
                block_type = world.get_block(x, y)
                
                if block_type == BLOCK_TYPES['AIR']:
                    if y + 1 < world.height:
                        below_block = world.get_block(x, y + 1)
                        if below_block != BLOCK_TYPES['AIR']:
                            if random.random() < MONSTER_SPAWN_RATE:
                                monster_type = random.choice(monster_types_list)
                                if y < 50 and monster_type == 'golem':
                                    continue
                                self.monsters.append(Monster(monster_type, x, y))
                                
    def update(self, world, player, dt):
        monsters_to_remove = []
        
        for i, monster in enumerate(self.monsters):
            monster.update(world, player, dt)
            
            if monster.health <= 0:
                monsters_to_remove.append(i)
                
        for i in reversed(monsters_to_remove):
            monster = self.monsters.pop(i)
            player.money += monster.value
            
    def render(self, surface, camera_x, camera_y):
        for monster in self.monsters:
            monster.render(surface, camera_x, camera_y)
            
    def check_collision_with_player(self, player):
        for monster in self.monsters:
            if int(monster.x) == int(player.x) and int(monster.y) == int(player.y):
                return monster
        return None
