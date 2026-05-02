import pygame
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import (
    SCREEN_WIDTH, SCREEN_HEIGHT, FPS, TILE_SIZE,
    WHITE, BLACK, GOLD, YELLOW, RED, GREEN, SKY_BLUE,
    BLOCK_TYPES, UPGRADES
)
from player import Player
from world import World
from monsters import MonsterManager
from ui import UIManager
from assets import get_assets

class GameState:
    MENU = 0
    PLAYING = 1
    PAUSED = 2
    GAME_OVER = 3

class Game:
    def __init__(self):
        pygame.init()
        
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("掘地求生 - 挖掘冒险")
        
        self.clock = pygame.time.Clock()
        self.running = True
        self.state = GameState.MENU
        
        self.assets = get_assets()
        
        self.world = None
        self.player = None
        self.monster_manager = None
        self.ui_manager = None
        
        self.camera_x = 0
        self.camera_y = 0
        
        self.mining_direction = None
        self.mining_key_held = False
        
    def start_new_game(self):
        self.world = World()
        self.player = Player()
        self.monster_manager = MonsterManager()
        self.monster_manager.spawn_monsters(self.world)
        self.ui_manager = UIManager()
        
        self.camera_x = 0
        self.camera_y = 0
        self.state = GameState.PLAYING
        
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                
            elif event.type == pygame.KEYDOWN:
                if self.state == GameState.MENU:
                    self.handle_menu_keydown(event)
                elif self.state == GameState.PLAYING:
                    self.handle_playing_keydown(event)
                elif self.state == GameState.PAUSED:
                    self.handle_paused_keydown(event)
                elif self.state == GameState.GAME_OVER:
                    self.handle_gameover_keydown(event)
                    
            elif event.type == pygame.KEYUP:
                if self.state == GameState.PLAYING:
                    self.handle_playing_keyup(event)
                    
    def handle_menu_keydown(self, event):
        if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
            self.start_new_game()
        elif event.key == pygame.K_ESCAPE:
            self.running = False
            
    def handle_playing_keydown(self, event):
        if event.key == pygame.K_ESCAPE:
            self.state = GameState.PAUSED
        elif event.key == pygame.K_p:
            self.state = GameState.PAUSED
        elif event.key == pygame.K_i:
            self.ui_manager.show_inventory = not self.ui_manager.show_inventory
        elif event.key == pygame.K_s and self.ui_manager.show_inventory:
            self.player.sell_items()
        elif event.key == pygame.K_SPACE:
            self.mining_key_held = True
            self.start_mining()
        elif event.key in [pygame.K_UP, pygame.K_w]:
            self.move_player(0, -1)
        elif event.key in [pygame.K_DOWN, pygame.K_s]:
            self.move_player(0, 1)
        elif event.key in [pygame.K_LEFT, pygame.K_a]:
            self.move_player(-1, 0)
            self.player.facing_right = False
        elif event.key in [pygame.K_RIGHT, pygame.K_d]:
            self.move_player(1, 0)
            self.player.facing_right = True
            
    def handle_playing_keyup(self, event):
        if event.key == pygame.K_SPACE:
            self.mining_key_held = False
            self.player.stop_mining()
            
    def handle_paused_keydown(self, event):
        if event.key == pygame.K_ESCAPE or event.key == pygame.K_p:
            self.state = GameState.PLAYING
            self.ui_manager.show_shop = False
        elif event.key == pygame.K_k:
            self.ui_manager.show_shop = not self.ui_manager.show_shop
        elif event.key == pygame.K_p and self.ui_manager.show_shop:
            self.ui_manager.show_shop = False
            self.state = GameState.PLAYING
        elif self.ui_manager.show_shop:
            if event.key == pygame.K_p:
                if self.player.apply_upgrade('pickaxe'):
                    pass
            elif event.key == pygame.K_s:
                if self.player.apply_upgrade('stamina'):
                    pass
            elif event.key == pygame.K_i:
                if self.player.apply_upgrade('inventory'):
                    pass
                    
    def handle_gameover_keydown(self, event):
        if event.key == pygame.K_r:
            self.start_new_game()
        elif event.key == pygame.K_ESCAPE:
            self.state = GameState.MENU
            
    def move_player(self, dx, dy):
        if self.ui_manager.show_inventory:
            return
            
        self.player.move(dx, dy, self.world)
        
        current_block = self.world.get_block(int(self.player.x), int(self.player.y))
        if current_block == BLOCK_TYPES['LAVA']:
            self.player.take_damage(10)
            
    def start_mining(self):
        if self.ui_manager.show_inventory:
            return
            
        target_x = int(self.player.x)
        target_y = int(self.player.y)
        
        if self.player.facing_right:
            target_x += 1
        else:
            target_x -= 1
            
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            target_x = int(self.player.x)
            target_y = int(self.player.y) - 1
        elif keys[pygame.K_DOWN] or keys[pygame.K_s]:
            target_x = int(self.player.x)
            target_y = int(self.player.y) + 1
            
        self.player.start_mining(target_x, target_y, self.world)
        
    def update(self, dt):
        if self.state == GameState.PLAYING:
            self.player.update(self.world, dt)
            
            if self.mining_key_held and self.player.is_mining:
                result = self.player.update_mining(dt, self.world)
                if result and result.get('success'):
                    pass
                    
            self.monster_manager.update(self.world, self.player, dt)
            
            self.world.update_falling_rocks(self.player)
            
            self.camera_x, self.camera_y = self.world.get_camera_position(self.player)
            
            if self.player.health <= 0:
                self.state = GameState.GAME_OVER
                
    def render(self):
        self.screen.fill(SKY_BLUE)
        
        if self.state == GameState.MENU:
            self.render_menu()
        elif self.state == GameState.PLAYING:
            self.render_game()
        elif self.state == GameState.PAUSED:
            self.render_game()
            if self.ui_manager.show_shop:
                self.ui_manager.render_shop(self.screen, self.player)
            else:
                self.ui_manager.render_pause_menu(self.screen)
        elif self.state == GameState.GAME_OVER:
            self.render_game()
            self.ui_manager.render_game_over(self.screen, self.player)
            
        pygame.display.flip()
        
    def render_menu(self):
        title = self.assets.render_text("掘地求生", 'title', GOLD)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100))
        self.screen.blit(title, title_rect)
        
        subtitle = self.assets.render_text("挖掘冒险", 'large', YELLOW)
        subtitle_rect = subtitle.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 40))
        self.screen.blit(subtitle, subtitle_rect)
        
        instructions = [
            "WASD 或 方向键: 移动",
            "空格键: 挖掘方块",
            "I: 打开背包",
            "P: 暂停游戏",
            "K: 打开商店(暂停时)"
        ]
        
        for i, instruction in enumerate(instructions):
            text = self.assets.render_text(instruction, 'medium', WHITE)
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50 + i * 30))
            self.screen.blit(text, text_rect)
            
        start_text = self.assets.render_text("按 空格键 或 回车键 开始游戏", 'large', GREEN)
        start_rect = start_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 80))
        self.screen.blit(start_text, start_rect)
        
        quit_text = self.assets.render_text("按 ESC 退出", 'small', WHITE)
        quit_rect = quit_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 40))
        self.screen.blit(quit_text, quit_rect)
        
    def render_game(self):
        self.world.render(self.screen, self.camera_x, self.camera_y)
        
        self.monster_manager.render(self.screen, self.camera_x, self.camera_y)
        
        self.player.render(self.screen, self.camera_x, self.camera_y)
        
        self.ui_manager.render_hud(self.screen, self.player)
        
        if self.ui_manager.show_inventory:
            self.ui_manager.render_inventory(self.screen, self.player)
            
    def run(self):
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0
            
            self.handle_events()
            self.update(dt)
            self.render()
            
        pygame.quit()
        sys.exit()

def main():
    game = Game()
    game.run()

if __name__ == "__main__":
    main()
