import pygame
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import (
    PLAYER_START_X, PLAYER_START_Y, MAX_STAMINA, STAMINA_REGEN_RATE,
    STAMINA_DRAIN_RATE, DIG_STAMINA_COST, MAX_INVENTORY_SIZE, STARTING_MONEY,
    TILE_SIZE, UPGRADES, BLOCK_TYPES, BLOCK_PROPERTIES, WHITE, BLACK, GREEN, YELLOW
)
from assets import get_assets

class Player:
    def __init__(self):
        self.x = PLAYER_START_X
        self.y = PLAYER_START_Y
        self.pixel_x = self.x * TILE_SIZE
        self.pixel_y = self.y * TILE_SIZE
        
        self.max_stamina = MAX_STAMINA
        self.current_stamina = self.max_stamina
        self.stamina_regen_rate = STAMINA_REGEN_RATE
        
        self.inventory = {}
        self.max_inventory_size = MAX_INVENTORY_SIZE
        self.money = STARTING_MONEY
        
        self.pickaxe_level = 1
        self.stamina_level = 1
        self.inventory_level = 1
        
        self.dig_progress = 0
        self.is_mining = False
        self.mining_target = None
        
        self.fuel = 100
        self.max_fuel = 100
        
        self.health = 100
        self.max_health = 100
        
        self.depth = 0
        self.max_depth = 0
        self.score = 0
        
        self.facing_right = True
        self.assets = get_assets()
        
        self.animation_state = 'idle'
        self.animation_timer = 0
        self.animation_frame = 0
        self.is_moving = False
        self.is_hurt = False
        self.hurt_timer = 0
        
        self.pickaxe_names = ['wood', 'stone', 'iron', 'gold', 'diamond']
        
    def update(self, world, dt):
        self.current_stamina = min(self.current_stamina + self.stamina_regen_rate * dt, self.max_stamina)
        
        if self.current_stamina > self.max_stamina:
            self.current_stamina = self.max_stamina
            
        self.depth = max(0, int(self.y) - PLAYER_START_Y)
        if self.depth > self.max_depth:
            self.max_depth = self.depth
            self.score = self.max_depth * 10
            
        self.animation_timer += dt
        
        if self.is_hurt:
            self.hurt_timer -= dt
            if self.hurt_timer <= 0:
                self.is_hurt = False
                
        if self.is_hurt:
            self.animation_state = 'hurt'
        elif self.is_mining:
            self.animation_state = 'mining'
            if self.animation_timer > 0.1:
                self.animation_timer = 0
                self.animation_frame = (self.animation_frame + 1) % 3
        elif self.is_moving:
            self.animation_state = 'walking'
            if self.animation_timer > 0.15:
                self.animation_timer = 0
                self.animation_frame = (self.animation_frame + 1) % 2
        else:
            self.animation_state = 'idle'
            self.animation_frame = 0
            
        self.is_moving = False
            
    def move(self, dx, dy, world):
        new_x = self.x + dx
        new_y = self.y + dy
        
        if new_x < 0 or new_x >= world.width:
            return False
            
        if new_y < 0 or new_y >= world.height:
            return False
            
        target_block = world.get_block(int(new_x), int(new_y))
        
        if target_block == BLOCK_TYPES['AIR']:
            self.x = new_x
            self.y = new_y
            self.pixel_x = self.x * TILE_SIZE
            self.pixel_y = self.y * TILE_SIZE
            
            if dx > 0:
                self.facing_right = True
            elif dx < 0:
                self.facing_right = False
                
            self.is_moving = True
            return True
            
        elif target_block == BLOCK_TYPES['LAVA']:
            self.take_damage(10)
            return False
            
        return False
        
    def can_dig(self, block_type, world):
        block_properties = BLOCK_PROPERTIES.get(block_type, {})
        hardness = block_properties.get('hardness', 0)
        
        if hardness == 0 and block_type != BLOCK_TYPES['AIR']:
            return False
            
        pickaxe_upgrade = UPGRADES['pickaxe']['levels'][self.pickaxe_level - 1]
        max_hardness = pickaxe_upgrade.get('max_hardness', 1)
        
        return hardness <= max_hardness
        
    def start_mining(self, target_x, target_y, world):
        if self.current_stamina < DIG_STAMINA_COST:
            return False, "体力不足"
            
        block_type = world.get_block(target_x, target_y)
        
        if block_type == BLOCK_TYPES['AIR']:
            return False, "目标是空气"
            
        if not self.can_dig(block_type, world):
            return False, "镐子等级不够"
            
        self.is_mining = True
        self.mining_target = (target_x, target_y)
        self.dig_progress = 0
        
        return True, "开始挖掘"
        
    def update_mining(self, dt, world):
        if not self.is_mining or not self.mining_target:
            return None
            
        target_x, target_y = self.mining_target
        block_type = world.get_block(target_x, target_y)
        
        if block_type == BLOCK_TYPES['AIR']:
            self.is_mining = False
            self.mining_target = None
            return None
            
        pickaxe_upgrade = UPGRADES['pickaxe']['levels'][self.pickaxe_level - 1]
        dig_speed = pickaxe_upgrade.get('dig_speed', 1)
        
        block_properties = BLOCK_PROPERTIES.get(block_type, {})
        hardness = block_properties.get('hardness', 1)
        
        self.dig_progress += dig_speed * dt
        
        required_progress = hardness * 10
        
        if self.dig_progress >= required_progress:
            self.current_stamina -= DIG_STAMINA_COST
            if self.current_stamina < 0:
                self.current_stamina = 0
                
            result = self.complete_mining(target_x, target_y, block_type, world)
            
            self.is_mining = False
            self.mining_target = None
            self.dig_progress = 0
            
            return result
            
        return None
        
    def complete_mining(self, x, y, block_type, world):
        block_properties = BLOCK_PROPERTIES.get(block_type, {})
        
        if 'fuel' in block_properties:
            self.fuel = min(self.max_fuel, self.fuel + block_properties['fuel'])
            
        value = block_properties.get('value', 0)
        
        if value > 0:
            inventory_count = sum(self.inventory.values())
            if inventory_count < self.max_inventory_size:
                item_name = block_properties.get('name', '未知物品')
                if item_name in self.inventory:
                    self.inventory[item_name] += 1
                else:
                    self.inventory[item_name] = 1
                    
        world.set_block(x, y, BLOCK_TYPES['AIR'])
        
        return {
            'success': True,
            'block_type': block_type,
            'value': value,
            'fuel_gained': block_properties.get('fuel', 0)
        }
        
    def stop_mining(self):
        self.is_mining = False
        self.mining_target = None
        self.dig_progress = 0
        
    def take_damage(self, amount):
        self.health -= amount
        if self.health < 0:
            self.health = 0
            
        self.is_hurt = True
        self.hurt_timer = 0.5
        
        return self.health <= 0
        
    def sell_items(self):
        total_value = 0
        for item_name, count in self.inventory.items():
            for block_type, properties in BLOCK_PROPERTIES.items():
                if properties.get('name') == item_name:
                    value = properties.get('value', 0)
                    total_value += value * count
                    break
                    
        self.money += total_value
        self.inventory = {}
        return total_value
        
    def can_apply_upgrade(self, upgrade_type):
        if upgrade_type not in UPGRADES:
            return False
            
        current_level = 0
        if upgrade_type == 'pickaxe':
            current_level = self.pickaxe_level
        elif upgrade_type == 'stamina':
            current_level = self.stamina_level
        elif upgrade_type == 'inventory':
            current_level = self.inventory_level
            
        if current_level >= len(UPGRADES[upgrade_type]['levels']):
            return False
            
        next_level_info = UPGRADES[upgrade_type]['levels'][current_level]
        price = next_level_info.get('price', 0)
        
        return self.money >= price
        
    def apply_upgrade(self, upgrade_type):
        if not self.can_apply_upgrade(upgrade_type):
            return False
            
        current_level = 0
        if upgrade_type == 'pickaxe':
            current_level = self.pickaxe_level
        elif upgrade_type == 'stamina':
            current_level = self.stamina_level
        elif upgrade_type == 'inventory':
            current_level = self.inventory_level
            
        next_level_info = UPGRADES[upgrade_type]['levels'][current_level]
        price = next_level_info.get('price', 0)
        
        self.money -= price
        
        if upgrade_type == 'pickaxe':
            self.pickaxe_level += 1
        elif upgrade_type == 'stamina':
            self.stamina_level += 1
            self.max_stamina = next_level_info.get('max_stamina', self.max_stamina)
            self.current_stamina = self.max_stamina
        elif upgrade_type == 'inventory':
            self.inventory_level += 1
            self.max_inventory_size = next_level_info.get('max_size', self.max_inventory_size)
            
        return True
        
    def render(self, surface, camera_x, camera_y):
        screen_x = self.pixel_x - camera_x
        screen_y = self.pixel_y - camera_y
        
        player_image = None
        
        if self.is_hurt:
            player_image = self.assets.get_image('player_hurt')
        elif self.is_mining:
            pickaxe_name = self.pickaxe_names[min(self.pickaxe_level - 1, len(self.pickaxe_names) - 1)]
            mining_frames = ['idle', 'swing_1', 'swing_2']
            frame_name = mining_frames[self.animation_frame % 3]
            player_image = self.assets.get_image(f'player_{pickaxe_name}_mining_{frame_name}')
            
            if not player_image:
                player_image = self.assets.get_image('player_mining')
        elif self.is_moving:
            walk_frames = ['walk_1', 'walk_2']
            frame_name = walk_frames[self.animation_frame % 2]
            player_image = self.assets.get_image(f'player_{frame_name}')
            
            if not player_image:
                player_image = self.assets.get_image('player_idle')
        else:
            player_image = self.assets.get_image('player_idle')
            
        if not player_image:
            player_image = self.assets.get_image('player')
            
        if player_image:
            if not self.facing_right:
                player_image = pygame.transform.flip(player_image, True, False)
            surface.blit(player_image, (screen_x + 2, screen_y + 2))
            
    def get_mining_progress_percent(self):
        if not self.is_mining or not self.mining_target:
            return 0
            
        block_type = None
        if self.mining_target:
            from world import World
            block_type = BLOCK_TYPES['STONE']
            
        pickaxe_upgrade = UPGRADES['pickaxe']['levels'][self.pickaxe_level - 1]
        dig_speed = pickaxe_upgrade.get('dig_speed', 1)
        
        block_properties = BLOCK_PROPERTIES.get(block_type, {})
        hardness = block_properties.get('hardness', 1)
        
        required_progress = hardness * 10
        
        if required_progress == 0:
            return 100
            
        return min(100, (self.dig_progress / required_progress) * 100)
