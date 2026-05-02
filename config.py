import pygame

# 游戏基本配置
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60
TILE_SIZE = 32
CAMERA_OFFSET_X = SCREEN_WIDTH // 2
CAMERA_OFFSET_Y = 100

# 颜色定义
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)
PURPLE = (128, 0, 128)
BROWN = (139, 69, 19)
GRAY = (128, 128, 128)
DARK_GRAY = (64, 64, 64)
LIGHT_BLUE = (173, 216, 230)
SKY_BLUE = (135, 206, 235)
DARK_BROWN = (101, 67, 33)
GOLD = (255, 215, 0)
SILVER = (192, 192, 192)
BRONZE = (205, 127, 50)
MAGENTA = (255, 0, 255)
CYAN = (0, 255, 255)

# 方块类型
BLOCK_TYPES = {
    'AIR': 0,
    'DIRT': 1,
    'STONE': 2,
    'COAL': 3,
    'IRON': 4,
    'GOLD': 5,
    'DIAMOND': 6,
    'FUEL': 7,
    'LAVA': 8,
    'FALLING_ROCK': 9,
    'BEDROCK': 10,
    'GRASS': 11
}

# 方块属性
BLOCK_PROPERTIES = {
    BLOCK_TYPES['AIR']: {'name': '空气', 'color': SKY_BLUE, 'hardness': 0, 'value': 0},
    BLOCK_TYPES['DIRT']: {'name': '泥土', 'color': BROWN, 'hardness': 1, 'value': 1},
    BLOCK_TYPES['STONE']: {'name': '石头', 'color': GRAY, 'hardness': 2, 'value': 2},
    BLOCK_TYPES['COAL']: {'name': '煤矿', 'color': DARK_GRAY, 'hardness': 2, 'value': 5},
    BLOCK_TYPES['IRON']: {'name': '铁矿', 'color': SILVER, 'hardness': 3, 'value': 15},
    BLOCK_TYPES['GOLD']: {'name': '金矿', 'color': GOLD, 'hardness': 4, 'value': 50},
    BLOCK_TYPES['DIAMOND']: {'name': '钻石', 'color': CYAN, 'hardness': 5, 'value': 200},
    BLOCK_TYPES['FUEL']: {'name': '燃料', 'color': ORANGE, 'hardness': 1, 'value': 0, 'fuel': 20},
    BLOCK_TYPES['LAVA']: {'name': '岩浆', 'color': RED, 'hardness': 0, 'damage': 10},
    BLOCK_TYPES['FALLING_ROCK']: {'name': '落石', 'color': DARK_GRAY, 'hardness': 2, 'value': 2, 'falling': True},
    BLOCK_TYPES['BEDROCK']: {'name': '基岩', 'color': BLACK, 'hardness': 999, 'value': 0},
    BLOCK_TYPES['GRASS']: {'name': '草地', 'color': GREEN, 'hardness': 1, 'value': 1}
}

# 玩家配置
PLAYER_START_X = 20
PLAYER_START_Y = 2
MAX_STAMINA = 100
STAMINA_REGEN_RATE = 0.5
STAMINA_DRAIN_RATE = 1
DIG_STAMINA_COST = 5

# 背包配置
MAX_INVENTORY_SIZE = 50
STARTING_MONEY = 0

# 升级配置
UPGRADES = {
    'pickaxe': {
        'name': '镐子升级',
        'levels': [
            {'level': 1, 'name': '木镐', 'dig_speed': 1, 'max_hardness': 1, 'price': 0},
            {'level': 2, 'name': '石镐', 'dig_speed': 1.5, 'max_hardness': 2, 'price': 50},
            {'level': 3, 'name': '铁镐', 'dig_speed': 2, 'max_hardness': 3, 'price': 200},
            {'level': 4, 'name': '金镐', 'dig_speed': 2.5, 'max_hardness': 4, 'price': 500},
            {'level': 5, 'name': '钻石镐', 'dig_speed': 3, 'max_hardness': 5, 'price': 1500}
        ]
    },
    'stamina': {
        'name': '体力上限升级',
        'levels': [
            {'level': 1, 'max_stamina': 100, 'price': 0},
            {'level': 2, 'max_stamina': 150, 'price': 100},
            {'level': 3, 'max_stamina': 200, 'price': 250},
            {'level': 4, 'max_stamina': 300, 'price': 500},
            {'level': 5, 'max_stamina': 500, 'price': 1000}
        ]
    },
    'inventory': {
        'name': '背包容量升级',
        'levels': [
            {'level': 1, 'max_size': 50, 'price': 0},
            {'level': 2, 'max_size': 75, 'price': 80},
            {'level': 3, 'max_size': 100, 'price': 200},
            {'level': 4, 'max_size': 150, 'price': 500},
            {'level': 5, 'max_size': 200, 'price': 1000}
        ]
    }
}

# 地图配置
MAP_WIDTH = 100
MAP_HEIGHT = 200
SURFACE_LAYERS = 5
CAVE_CHANCE = 0.03
ORE_SPAWN_RATES = {
    'COAL': {'min_depth': 5, 'max_depth': 50, 'chance': 0.08},
    'IRON': {'min_depth': 15, 'max_depth': 80, 'chance': 0.05},
    'GOLD': {'min_depth': 40, 'max_depth': 120, 'chance': 0.02},
    'DIAMOND': {'min_depth': 80, 'max_depth': 200, 'chance': 0.01},
    'FUEL': {'min_depth': 10, 'max_depth': 100, 'chance': 0.03}
}

LAVA_SPAWN_RATE = 0.005
LAVA_MIN_DEPTH = 100

FALLING_ROCK_CHANCE = 0.02
FALLING_ROCK_MIN_DEPTH = 20

# 怪物配置
MONSTER_SPAWN_RATE = 0.003
MONSTER_MIN_DEPTH = 30
MONSTER_TYPES = {
    'bat': {
        'name': '蝙蝠',
        'color': PURPLE,
        'health': 20,
        'damage': 5,
        'speed': 2,
        'value': 10
    },
    'worm': {
        'name': '蠕虫',
        'color': MAGENTA,
        'health': 40,
        'damage': 10,
        'speed': 1,
        'value': 25
    },
    'golem': {
        'name': '石傀儡',
        'color': DARK_GRAY,
        'health': 100,
        'damage': 20,
        'speed': 0.5,
        'value': 100
    }
}

# 深度分数配置
DEPTH_SCORE_MULTIPLIER = 10
