import pygame
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import (
    WHITE, BLACK, RED, GREEN, YELLOW, ORANGE, GOLD,
    TILE_SIZE, UPGRADES, SCREEN_WIDTH, SCREEN_HEIGHT
)
from assets import get_assets

class UIManager:
    def __init__(self):
        self.assets = get_assets()
        self.show_inventory = False
        self.show_shop = False
        self.selected_slot = 0
        
    def render_hud(self, surface, player):
        self.render_health_bar(surface, 25, 25, player.health, player.max_health)
        self.render_stamina_bar(surface, 25, 60, player.current_stamina, player.max_stamina)
        self.render_fuel_bar(surface, 25, 95, player.fuel, player.max_fuel)
        
        self.render_stats(surface, player)
        
        if player.is_mining:
            self.render_mining_progress(surface, player)
            
        self.render_hints(surface)
        
    def render_bar_with_icon(self, surface, x, y, current, max_val, bar_type, icon_name):
        bar_width = 220
        bar_height = 24
        
        ratio = current / max_val if max_val > 0 else 0
        
        bg_image = self.assets.get_image('bar_background')
        if bg_image:
            surface.blit(bg_image, (x + 28, y))
        else:
            pygame.draw.rect(surface, (60, 60, 70), (x + 28, y, bar_width, bar_height), border_radius=10)
            pygame.draw.rect(surface, (80, 80, 100), (x + 28, y, bar_width, bar_height), 2, border_radius=10)
            
        bar_fill_image = self.assets.get_image(f'bar_{bar_type}')
        if bar_fill_image:
            fill_width = int((bar_width - 8) * ratio)
            if fill_width > 0:
                cropped_fill = pygame.Surface((fill_width, bar_height - 8), pygame.SRCALPHA)
                cropped_fill.blit(bar_fill_image, (0, 0))
                surface.blit(cropped_fill, (x + 32, y + 4))
        else:
            fill_width = int((bar_width - 4) * ratio)
            if fill_width > 0:
                if bar_type == 'health':
                    color = RED if ratio < 0.3 else GREEN
                elif bar_type == 'stamina':
                    color = YELLOW
                else:
                    color = ORANGE
                pygame.draw.rect(surface, color, (x + 30, y + 2, fill_width, bar_height - 4), border_radius=8)
                
        icon = self.assets.get_image(icon_name)
        if icon:
            surface.blit(icon, (x, y))
            
        text = self.assets.render_text(f"{int(current)}/{max_val}", 'small', WHITE)
        text_rect = text.get_rect(midleft=(x + 35, y + bar_height // 2))
        surface.blit(text, text_rect)
        
    def render_health_bar(self, surface, x, y, current, max_val):
        self.render_bar_with_icon(surface, x, y, current, max_val, 'health', 'icon_heart')
        
    def render_stamina_bar(self, surface, x, y, current, max_val):
        self.render_bar_with_icon(surface, x, y, current, max_val, 'stamina', 'icon_stamina')
        
    def render_fuel_bar(self, surface, x, y, current, max_val):
        self.render_bar_with_icon(surface, x, y, current, max_val, 'fuel', 'icon_fuel')
        
    def render_stats(self, surface, player):
        stats_x = SCREEN_WIDTH - 230
        stats_y = 20
        
        panel_width = 210
        panel_height = 160
        
        background = pygame.Surface((panel_width, panel_height), pygame.SRCALPHA)
        for y_pixel in range(panel_height):
            ratio = y_pixel / panel_height
            r = int(60 * (1 - ratio) + 40 * ratio)
            g = int(65 * (1 - ratio) + 45 * ratio)
            b = int(80 * (1 - ratio) + 60 * ratio)
            pygame.draw.line(background, (r, g, b, 230), (0, y_pixel), (panel_width, y_pixel))
            
        surface.blit(background, (stats_x, stats_y))
        
        pygame.draw.rect(surface, (100, 100, 120), (stats_x, stats_y, panel_width, panel_height), 2, border_radius=10)
        
        for i in range(3):
            pygame.draw.line(surface, (150, 150, 170), (stats_x + 10 + i * 10, stats_y + 10), (stats_x + 10 + i * 10, stats_y + 25), 2)
            pygame.draw.line(surface, (150, 150, 170), (stats_x + panel_width - 10 - i * 10, stats_y + 10), (stats_x + panel_width - 10 - i * 10, stats_y + 25), 2)
            
        gold_icon = self.assets.get_image('icon_gold')
        if gold_icon:
            surface.blit(gold_icon, (stats_x + 10, stats_y + 25))
            
        money_text = self.assets.render_text(f"{player.money}", 'medium', GOLD)
        surface.blit(money_text, (stats_x + 40, stats_y + 26))
        
        depth_label = self.assets.render_text("当前深度:", 'small', WHITE)
        surface.blit(depth_label, (stats_x + 10, stats_y + 55))
        depth_value = self.assets.render_text(f"{player.depth}m", 'medium', (150, 220, 255))
        surface.blit(depth_value, (stats_x + 100, stats_y + 52))
        
        max_depth_label = self.assets.render_text("最深记录:", 'small', WHITE)
        surface.blit(max_depth_label, (stats_x + 10, stats_y + 80))
        max_depth_value = self.assets.render_text(f"{player.max_depth}m", 'medium', (255, 200, 100))
        surface.blit(max_depth_value, (stats_x + 100, stats_y + 77))
        
        score_label = self.assets.render_text("分数:", 'small', WHITE)
        surface.blit(score_label, (stats_x + 10, stats_y + 105))
        score_value = self.assets.render_text(f"{player.score}", 'medium', YELLOW)
        surface.blit(score_value, (stats_x + 100, stats_y + 102))
        
        inventory_count = sum(player.inventory.values())
        inventory_label = self.assets.render_text("背包:", 'small', WHITE)
        surface.blit(inventory_label, (stats_x + 10, stats_y + 130))
        inventory_value = self.assets.render_text(f"{inventory_count}/{player.max_inventory_size}", 'medium', WHITE)
        surface.blit(inventory_value, (stats_x + 100, stats_y + 127))
        
    def render_mining_progress(self, surface, player):
        progress_x = SCREEN_WIDTH // 2 - 100
        progress_y = SCREEN_HEIGHT - 80
        bar_width = 200
        bar_height = 30
        
        progress = player.get_mining_progress_percent()
        
        pygame.draw.rect(surface, (80, 80, 80), (progress_x, progress_y, bar_width, bar_height), border_radius=5)
        
        fill_width = int(bar_width * (progress / 100))
        if fill_width > 0:
            pygame.draw.rect(surface, GOLD, (progress_x + 2, progress_y + 2, fill_width - 4, bar_height - 4), border_radius=3)
            
        pygame.draw.rect(surface, (50, 50, 50), (progress_x, progress_y, bar_width, bar_height), 2, border_radius=5)
        
        text = self.assets.render_text(f"挖掘中... {int(progress)}%", 'medium', WHITE)
        text_rect = text.get_rect(center=(progress_x + bar_width // 2, progress_y + bar_height // 2))
        surface.blit(text, text_rect)
        
    def render_hints(self, surface):
        hints = [
            "WASD/方向键: 移动",
            "空格键: 挖掘(面朝方向)",
            "I: 打开背包",
            "P: 暂停",
            "ESC: 返回菜单"
        ]
        
        hint_x = 20
        hint_y = SCREEN_HEIGHT - 150
        
        for i, hint in enumerate(hints):
            text = self.assets.render_text(hint, 'small', WHITE)
            surface.blit(text, (hint_x, hint_y + i * 20))
            
    def render_inventory(self, surface, player):
        panel_x = SCREEN_WIDTH // 2 - 200
        panel_y = SCREEN_HEIGHT // 2 - 250
        panel_width = 400
        panel_height = 500
        
        panel_image = self.assets.get_image('panel')
        if panel_image:
            scaled_panel = pygame.transform.scale(panel_image, (panel_width, panel_height))
            surface.blit(scaled_panel, (panel_x, panel_y))
        else:
            pygame.draw.rect(surface, (50, 50, 60), (panel_x, panel_y, panel_width, panel_height), border_radius=10)
            pygame.draw.rect(surface, (80, 80, 90), (panel_x, panel_y, panel_width, panel_height), 3, border_radius=10)
            
        title = self.assets.render_text("背包", 'title', WHITE)
        title_rect = title.get_rect(center=(panel_x + panel_width // 2, panel_y + 30))
        surface.blit(title, title_rect)
        
        slot_size = 50
        slots_per_row = 6
        start_x = panel_x + 40
        start_y = panel_y + 80
        
        slot_image = self.assets.get_image('inventory_slot')
        if slot_image:
            slot_image = pygame.transform.scale(slot_image, (slot_size, slot_size))
            
        inventory_items = list(player.inventory.items())
        
        for i in range(player.max_inventory_size):
            row = i // slots_per_row
            col = i % slots_per_row
            
            slot_x = start_x + col * (slot_size + 10)
            slot_y = start_y + row * (slot_size + 10)
            
            if slot_y + slot_size > panel_y + panel_height - 100:
                break
                
            if slot_image:
                surface.blit(slot_image, (slot_x, slot_y))
            else:
                pygame.draw.rect(surface, (60, 60, 70), (slot_x, slot_y, slot_size, slot_size), border_radius=5)
                pygame.draw.rect(surface, (90, 90, 100), (slot_x, slot_y, slot_size, slot_size), 2, border_radius=5)
                
            if i < len(inventory_items):
                item_name, count = inventory_items[i]
                
                name_text = self.assets.render_text(item_name[:4], 'small', WHITE)
                name_rect = name_text.get_rect(center=(slot_x + slot_size // 2, slot_y + 15))
                surface.blit(name_text, name_rect)
                
                count_text = self.assets.render_text(f"x{count}", 'small', WHITE)
                count_rect = count_text.get_rect(center=(slot_x + slot_size // 2, slot_y + slot_size - 15))
                surface.blit(count_text, count_rect)
                
        sell_text = self.assets.render_text("按 S 出售所有物品", 'medium', YELLOW)
        sell_rect = sell_text.get_rect(center=(panel_x + panel_width // 2, panel_y + panel_height - 50))
        surface.blit(sell_text, sell_rect)
        
        close_text = self.assets.render_text("按 I 关闭背包", 'small', WHITE)
        close_rect = close_text.get_rect(center=(panel_x + panel_width // 2, panel_y + panel_height - 25))
        surface.blit(close_text, close_rect)
        
    def render_shop(self, surface, player):
        panel_x = SCREEN_WIDTH // 2 - 250
        panel_y = SCREEN_HEIGHT // 2 - 280
        panel_width = 500
        panel_height = 560
        
        pygame.draw.rect(surface, (50, 50, 60), (panel_x, panel_y, panel_width, panel_height), border_radius=10)
        pygame.draw.rect(surface, (80, 80, 90), (panel_x, panel_y, panel_width, panel_height), 3, border_radius=10)
        
        title = self.assets.render_text("商店", 'title', GOLD)
        title_rect = title.get_rect(center=(panel_x + panel_width // 2, panel_y + 30))
        surface.blit(title, title_rect)
        
        money_text = self.assets.render_text(f"金币: {player.money}", 'large', GOLD)
        money_rect = money_text.get_rect(center=(panel_x + panel_width // 2, panel_y + 70))
        surface.blit(money_text, money_rect)
        
        item_y = panel_y + 110
        item_height = 90
        
        upgrade_items = [
            ('pickaxe', '镐子升级', player.pickaxe_level),
            ('stamina', '体力上限升级', player.stamina_level),
            ('inventory', '背包容量升级', player.inventory_level)
        ]
        
        for upgrade_type, display_name, current_level in upgrade_items:
            pygame.draw.rect(surface, (60, 60, 70), (panel_x + 20, item_y, panel_width - 40, item_height), border_radius=5)
            pygame.draw.rect(surface, (90, 90, 100), (panel_x + 20, item_y, panel_width - 40, item_height), 2, border_radius=5)
            
            upgrade_config = UPGRADES[upgrade_type]
            levels = upgrade_config['levels']
            
            if current_level < len(levels):
                current_info = levels[current_level - 1]
                next_info = levels[current_level]
                
                name_text = self.assets.render_text(f"{display_name} (等级 {current_level}/{len(levels)})", 'medium', WHITE)
                surface.blit(name_text, (panel_x + 30, item_y + 10))
                
                current_desc = f"当前: "
                if upgrade_type == 'pickaxe':
                    current_desc += f"挖掘速度 x{current_info['dig_speed']}, 最大硬度 {current_info['max_hardness']}"
                elif upgrade_type == 'stamina':
                    current_desc += f"体力上限 {current_info['max_stamina']}"
                elif upgrade_type == 'inventory':
                    current_desc += f"背包容量 {current_info['max_size']}"
                    
                current_desc_text = self.assets.render_text(current_desc, 'small', WHITE)
                surface.blit(current_desc_text, (panel_x + 30, item_y + 35))
                
                next_desc = f"下一级: "
                if upgrade_type == 'pickaxe':
                    next_desc += f"挖掘速度 x{next_info['dig_speed']}, 最大硬度 {next_info['max_hardness']}"
                elif upgrade_type == 'stamina':
                    next_desc += f"体力上限 {next_info['max_stamina']}"
                elif upgrade_type == 'inventory':
                    next_desc += f"背包容量 {next_info['max_size']}"
                    
                next_desc_text = self.assets.render_text(next_desc, 'small', YELLOW)
                surface.blit(next_desc_text, (panel_x + 30, item_y + 55))
                
                can_afford = player.money >= next_info['price']
                price_color = GREEN if can_afford else RED
                price_text = self.assets.render_text(f"价格: {next_info['price']} 金币", 'medium', price_color)
                surface.blit(price_text, (panel_x + 30, item_y + 70))
                
                key_text = self.assets.render_text(f"按 {upgrade_type[0].upper()} 购买", 'small', WHITE if can_afford else (100, 100, 100))
                surface.blit(key_text, (panel_x + panel_width - 150, item_y + 70))
            else:
                name_text = self.assets.render_text(f"{display_name} (已满级)", 'medium', WHITE)
                surface.blit(name_text, (panel_x + 30, item_y + 10))
                
                max_text = self.assets.render_text("已达到最高等级", 'medium', YELLOW)
                max_rect = max_text.get_rect(center=(panel_x + panel_width // 2, item_y + 50))
                surface.blit(max_text, max_rect)
                
            item_y += item_height + 10
            
        close_text = self.assets.render_text("按 P 关闭商店", 'small', WHITE)
        close_rect = close_text.get_rect(center=(panel_x + panel_width // 2, panel_y + panel_height - 25))
        surface.blit(close_text, close_rect)
        
    def render_pause_menu(self, surface):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        surface.blit(overlay, (0, 0))
        
        title = self.assets.render_text("游戏暂停", 'title', WHITE)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100))
        surface.blit(title, title_rect)
        
        resume_text = self.assets.render_text("按 P 继续游戏", 'large', WHITE)
        resume_rect = resume_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        surface.blit(resume_text, resume_rect)
        
        shop_text = self.assets.render_text("按 K 打开商店", 'medium', WHITE)
        shop_rect = shop_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
        surface.blit(shop_text, shop_rect)
        
        quit_text = self.assets.render_text("按 ESC 返回主菜单", 'medium', WHITE)
        quit_rect = quit_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 100))
        surface.blit(quit_text, quit_rect)
        
    def render_game_over(self, surface, player):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        surface.blit(overlay, (0, 0))
        
        title = self.assets.render_text("游戏结束", 'title', RED)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 120))
        surface.blit(title, title_rect)
        
        score_text = self.assets.render_text(f"最终分数: {player.score}", 'large', YELLOW)
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 60))
        surface.blit(score_text, score_rect)
        
        depth_text = self.assets.render_text(f"最深记录: {player.max_depth}m", 'medium', WHITE)
        depth_rect = depth_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 20))
        surface.blit(depth_text, depth_rect)
        
        money_text = self.assets.render_text(f"剩余金币: {player.money}", 'medium', GOLD)
        money_rect = money_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20))
        surface.blit(money_text, money_rect)
        
        restart_text = self.assets.render_text("按 R 重新开始", 'large', WHITE)
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 80))
        surface.blit(restart_text, restart_rect)
        
        quit_text = self.assets.render_text("按 ESC 返回主菜单", 'medium', WHITE)
        quit_rect = quit_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 130))
        surface.blit(quit_text, quit_rect)
