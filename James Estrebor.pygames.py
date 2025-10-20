import pygame
import random
import sys
import math

# Initialize pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Monkey Banana Catcher")

# Colors
WHITE = (255, 255, 255)
BROWN = (139, 69, 19)
YELLOW = (255, 215, 0)
BLACK = (0, 0, 0)
GREEN = (34, 139, 34)
BLUE = (135, 206, 235)
RED = (255, 0, 0)

# Clock
clock = pygame.time.Clock()
FPS = 60

# Game states
MENU = 0
PLAYING = 1
GAME_OVER = 2
LEVEL_COMPLETE = 3

# Game variables
game_state = MENU
current_level = 1
score = 0
lives = 5
level_target = 10  # Bananas to catch to complete level

# Monkey (player)
monkey_width, monkey_height = 80, 80
monkey_x = WIDTH // 2 - monkey_width // 2
monkey_y = HEIGHT - monkey_height - 20
monkey_speed = 7

# Banana
banana_width, banana_height = 30, 40
bananas = []
banana_speed = 5
SPAWN_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(SPAWN_EVENT, 1200)  # spawn banana every 1.2 sec

# Obstacles (for higher levels)
obstacles = []
obstacle_width, obstacle_height = 60, 30
obstacle_speed = 4

# Fonts
font_large = pygame.font.SysFont("Arial", 48, bold=True)
font_medium = pygame.font.SysFont("Arial", 36)
font_small = pygame.font.SysFont("Arial", 24)

# Load images (using placeholders - in a real game you'd load actual images)
def create_monkey_surface():
    surf = pygame.Surface((monkey_width, monkey_height), pygame.SRCALPHA)
    # Body
    pygame.draw.ellipse(surf, BROWN, (10, 10, 60, 60))
    # Face
    pygame.draw.ellipse(surf, (200, 150, 100), (20, 20, 40, 40))
    # Eyes
    pygame.draw.ellipse(surf, BLACK, (30, 30, 8, 8))
    pygame.draw.ellipse(surf, BLACK, (50, 30, 8, 8))
    # Mouth
    pygame.draw.arc(surf, BLACK, (30, 40, 20, 15), 0, math.pi, 2)
    return surf

def create_banana_surface():
    surf = pygame.Surface((banana_width, banana_height), pygame.SRCALPHA)
    # Banana shape
    pygame.draw.ellipse(surf, YELLOW, (0, 5, 25, 30))
    pygame.draw.ellipse(surf, YELLOW, (5, 0, 25, 30))
    # Stem
    pygame.draw.rect(surf, (139, 69, 19), (0, 15, 5, 5))
    return surf

def create_obstacle_surface():
    surf = pygame.Surface((obstacle_width, obstacle_height), pygame.SRCALPHA)
    pygame.draw.rect(surf, RED, (0, 0, obstacle_width, obstacle_height))
    pygame.draw.rect(surf, (200, 0, 0), (5, 5, obstacle_width-10, obstacle_height-10))
    return surf

# Create surfaces
monkey_img = create_monkey_surface()
banana_img = create_banana_surface()
obstacle_img = create_obstacle_surface()

# Background
background = pygame.Surface((WIDTH, HEIGHT))
background.fill(BLUE)
# Draw some clouds
for i in range(5):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT // 2)
    size = random.randint(40, 100)
    pygame.draw.ellipse(background, WHITE, (x, y, size, size//2))
    pygame.draw.ellipse(background, WHITE, (x+size//3, y-size//6, size, size//2))
    pygame.draw.ellipse(background, WHITE, (x-size//3, y-size//6, size, size//2))

# Draw ground
pygame.draw.rect(background, GREEN, (0, HEIGHT - 20, WIDTH, 20))

def draw_monkey(x, y):
    screen.blit(monkey_img, (x, y))

def draw_banana(x, y):
    screen.blit(banana_img, (x, y))

def draw_obstacle(x, y):
    screen.blit(obstacle_img, (x, y))

def reset_level():
    global bananas, obstacles, monkey_x, monkey_y, score, lives
    bananas.clear()
    obstacles.clear()
    monkey_x = WIDTH // 2 - monkey_width // 2
    monkey_y = HEIGHT - monkey_height - 20

def next_level():
    global current_level, banana_speed, level_target, obstacles
    current_level += 1
    banana_speed = min(banana_speed + 1, 10)  # Increase speed but cap at 10
    level_target = 10 + (current_level - 1) * 5  # Increase target each level
    
    # Add obstacles from level 2 onwards
    if current_level >= 2:
        obstacles.append([random.randint(0, WIDTH - obstacle_width), -obstacle_height])
    
    reset_level()

def show_menu():
    screen.blit(background, (0, 0))
    
    title = font_large.render("Monkey Banana Catcher", True, BROWN)
    start_text = font_medium.render("Press SPACE to Start", True, BLACK)
    instructions = font_small.render("Use LEFT and RIGHT arrows to move", True, BLACK)
    
    screen.blit(title, (WIDTH//2 - title.get_width()//2, HEIGHT//4))
    screen.blit(start_text, (WIDTH//2 - start_text.get_width()//2, HEIGHT//2))
    screen.blit(instructions, (WIDTH//2 - instructions.get_width()//2, HEIGHT//2 + 50))
    
    pygame.display.flip()

def show_level_complete():
    screen.blit(background, (0, 0))
    
    title = font_large.render(f"Level {current_level} Complete!", True, BROWN)
    score_text = font_medium.render(f"Score: {score}", True, BLACK)
    next_text = font_medium.render("Press SPACE for Next Level", True, BLACK)
    
    screen.blit(title, (WIDTH//2 - title.get_width()//2, HEIGHT//4))
    screen.blit(score_text, (WIDTH//2 - score_text.get_width()//2, HEIGHT//2))
    screen.blit(next_text, (WIDTH//2 - next_text.get_width()//2, HEIGHT//2 + 50))
    
    pygame.display.flip()

def game_over():
    screen.blit(background, (0, 0))
    
    title = font_large.render("GAME OVER", True, RED)
    score_text = font_medium.render(f"Final Score: {score}", True, BLACK)
    restart_text = font_medium.render("Press R to Restart", True, BLACK)
    
    screen.blit(title, (WIDTH//2 - title.get_width()//2, HEIGHT//4))
    screen.blit(score_text, (WIDTH//2 - score_text.get_width()//2, HEIGHT//2))
    screen.blit(restart_text, (WIDTH//2 - restart_text.get_width()//2, HEIGHT//2 + 50))
    
    pygame.display.flip()

# Game loop
running = True
while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        if game_state == MENU:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                game_state = PLAYING
                reset_level()
        
        elif game_state == PLAYING:
            if event.type == SPAWN_EVENT:
                bananas.append([random.randint(0, WIDTH - banana_width), -banana_height])
                
                # Occasionally spawn obstacles in higher levels
                if current_level >= 2 and random.random() < 0.3:
                    obstacles.append([random.randint(0, WIDTH - obstacle_width), -obstacle_height])
        
        elif game_state == LEVEL_COMPLETE:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                next_level()
                game_state = PLAYING
        
        elif game_state == GAME_OVER:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                # Reset game
                current_level = 1
                score = 0
                lives = 5
                banana_speed = 5
                level_target = 10
                reset_level()
                game_state = PLAYING
    
    # Draw background
    screen.blit(background, (0, 0))
    
    if game_state == MENU:
        show_menu()
    
    elif game_state == PLAYING:
        # Controls
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and monkey_x > 0:
            monkey_x -= monkey_speed
        if keys[pygame.K_RIGHT] and monkey_x < WIDTH - monkey_width:
            monkey_x += monkey_speed
        
        # Draw monkey
        draw_monkey(monkey_x, monkey_y)
        
        # Update bananas
        for banana in bananas[:]:
            banana[1] += banana_speed  # falling speed
            draw_banana(banana[0], banana[1])
            
            # Rectangles for collision
            monkey_rect = pygame.Rect(monkey_x, monkey_y, monkey_width, monkey_height)
            banana_rect = pygame.Rect(banana[0], banana[1], banana_width, banana_height)
            
            if monkey_rect.colliderect(banana_rect):
                score += 10
                bananas.remove(banana)
                
                # Check if level is complete
                if score >= current_level * level_target:
                    game_state = LEVEL_COMPLETE
            
            elif banana[1] > HEIGHT:  # missed banana
                lives -= 1
                bananas.remove(banana)
                if lives <= 0:
                    game_state = GAME_OVER
        
        # Update obstacles
        for obstacle in obstacles[:]:
            obstacle[1] += obstacle_speed
            draw_obstacle(obstacle[0], obstacle[1])
            
            # Rectangles for collision
            monkey_rect = pygame.Rect(monkey_x, monkey_y, monkey_width, monkey_height)
            obstacle_rect = pygame.Rect(obstacle[0], obstacle[1], obstacle_width, obstacle_height)
            
            if monkey_rect.colliderect(obstacle_rect):
                lives -= 1
                obstacles.remove(obstacle)
                if lives <= 0:
                    game_state = GAME_OVER
            
            elif obstacle[1] > HEIGHT:  # obstacle off screen
                obstacles.remove(obstacle)
        
        # HUD (Score + Lives + Level)
        score_text = font_small.render(f"Score: {score}", True, BLACK)
        lives_text = font_small.render(f"Lives: {lives}", True, BLACK)
        level_text = font_small.render(f"Level: {current_level}", True, BLACK)
        target_text = font_small.render(f"Target: {current_level * level_target}", True, BLACK)
        
        screen.blit(score_text, (10, 10))
        screen.blit(lives_text, (WIDTH - 120, 10))
        screen.blit(level_text, (WIDTH // 2 - 50, 10))
        screen.blit(target_text, (10, 40))
        
        # Progress bar
        progress_width = 200
        progress_height = 20
        progress = min(score / (current_level * level_target), 1.0)
        pygame.draw.rect(screen, (200, 200, 200), (WIDTH // 2 - progress_width // 2, 40, progress_width, progress_height))
        pygame.draw.rect(screen, GREEN, (WIDTH // 2 - progress_width // 2, 40, progress_width * progress, progress_height))
        
        pygame.display.flip()
    
    elif game_state == LEVEL_COMPLETE:
        show_level_complete()
    
    elif game_state == GAME_OVER:
        game_over()
    
    clock.tick(FPS)

pygame.quit()
sys.exit()