import pygame
import sys
import random

pygame.init()
pygame.mixer.init()

screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
WIDTH, HEIGHT = screen.get_size()
pygame.display.set_caption("Bonzi Assistant Gold")

clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 28, bold=True)

def safe_load_img(path, size=None):
    try:
        img = pygame.image.load(path).convert_alpha()
        if size: img = pygame.transform.scale(img, size)
        return img
    except:
        temp = pygame.Surface(size if size else (100, 100))
        temp.fill((255, 0, 255))
        return temp

bonzi_img = safe_load_img("bonzi-removebg-preview.png", (250, 250))
bsod_img = safe_load_img("DeathScreen_1528185567.png", (WIDTH, HEIGHT))

def safe_load_sound(path):
    try: return pygame.mixer.Sound(path)
    except: return None

intro_sound = safe_load_sound("bonzivoice.mp3")
laugh_sound = safe_load_sound("audio_e1fa2d99_1766920828285.mp3")
glitch_sound = safe_load_sound("windows-10-usb-sound-effect-made-with-Voicemod.mp3")

LEVELS_MAPS = [
    [
        "00000000000000000",
        "0S111110000000000",
        "00000010001111100",
        "00000011111000100",
        "000000000000001E0",
        "00000000000000000"
    ],
    [
        "000000000",
        "0S1100000",
        "0001111E0",
        "000000000"
    ],
    [
        "000000000",
        "0S10000E0",
        "001000110",
        "001111100",
        "000000000"
    ]
]

def generate_maze(level_idx):
    grid = LEVELS_MAPS[level_idx]
    rows = len(grid)
    cols = len(grid[0])
    tile_w = WIDTH // cols
    tile_h = HEIGHT // rows
    path_rects = []
    start_pos = (0, 0)
    end_rect = None
    for r in range(rows):
        for c in range(cols):
            rect = pygame.Rect(c * tile_w, r * tile_h, tile_w, tile_h)
            if grid[r][c] in ["1", "S", "E"]:
                path_rects.append(rect)
            if grid[r][c] == "S":
                start_pos = rect.center
            if grid[r][c] == "E":
                end_rect = rect
    return path_rects, start_pos, end_rect

INTRO, LAUGH, POPUPS, FREEZE, BSOD, MAZE, SCREAMER, VIRUS = 0, 1, 2, 3, 4, 5, 6, 7
state = INTRO
timer = 0
current_level = 0
maze_paths, start_p, finish_rect = generate_maze(0)
virus_errors = []

def reset_to_start():
    pygame.mouse.set_pos(start_p)

def draw_text(text, y, color=(255, 255, 255)):
    txt = font.render(text, True, color)
    screen.blit(txt, txt.get_rect(center=(WIDTH // 2, y)))

running = True
sounds_played = {"intro": False, "laugh": False, "glitch": False}

while running:
    dt = clock.tick(60)
    timer += dt
    m_pos = pygame.mouse.get_pos()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE: running = False
            if state == INTRO and event.key == pygame.K_SPACE:
                state = LAUGH; timer = 0

    screen.fill((0, 0, 0))

    if state == INTRO:
        screen.blit(bonzi_img, (WIDTH//2 - 125, HEIGHT//2 - 150))
        draw_text("Я твій віртуальний помічник. Я НЕ ВІРУС.", HEIGHT - 150)
        draw_text("Натисни ПРОБІЛ", HEIGHT - 100)
        if intro_sound and not sounds_played["intro"]:
            intro_sound.play(); sounds_played["intro"] = True

    elif state == LAUGH:
        draw_text("ХАХАХАХАХАХАХА", HEIGHT // 2, (255, 0, 0))
        if laugh_sound and not sounds_played["laugh"]:
            laugh_sound.play(); sounds_played["laugh"] = True
        if timer > 2000: state = POPUPS; timer = 0

    elif state == POPUPS:
        for i in range(15):
            x = (i * 120) % (WIDTH - 100)
            y = (i * 80) % (HEIGHT - 100)
            pygame.draw.rect(screen, (200, 200, 200), (x, y, 200, 120))
            pygame.draw.rect(screen, (0, 0, 0), (x, y, 200, 120), 3)
            pygame.draw.line(screen, (0, 0, 0), (x, y+25), (x+200, y+25), 2)
        if glitch_sound and not sounds_played["glitch"]:
            glitch_sound.play(loops=3); sounds_played["glitch"] = True
        if timer > 2500: state = FREEZE; timer = 0

    elif state == FREEZE:
        if timer > 2000: state = BSOD; timer = 0

    elif state == BSOD:
        screen.blit(bsod_img, (0, 0))
        if timer > 4000:
            state = MAZE
            pygame.mouse.set_visible(False)
            reset_to_start()

    elif state == MAZE:
        for p in maze_paths:
            pygame.draw.rect(screen, (0, 120, 255), p)

        pygame.draw.rect(screen, (255, 215, 0), finish_rect)
        
        on_path = any(p.collidepoint(m_pos) for p in maze_paths)
        if not on_path:
            reset_to_start()

        if finish_rect.collidepoint(m_pos):
            current_level += 1
            if current_level < len(LEVELS_MAPS):
                maze_paths, start_p, finish_rect = generate_maze(current_level)
                reset_to_start()
            else:
                state = SCREAMER; timer = 0

        pygame.draw.rect(screen, (255, 0, 0), (m_pos[0]-12, m_pos[1]-12, 24, 24))

    elif state == SCREAMER:
        screen.fill((255, 0, 0))
        if timer > 1500:
            state = VIRUS; timer = 0

    elif state == VIRUS:
        if timer % 5 == 0:
            virus_errors.append([random.randint(0, WIDTH-200), random.randint(0, HEIGHT-100)])
        for pos in virus_errors:
            pygame.draw.rect(screen, (220, 220, 220), (pos[0], pos[1], 250, 130))
            pygame.draw.rect(screen, (0, 0, 0), (pos[0], pos[1], 250, 130), 2)
            pygame.draw.rect(screen, (0, 0, 150), (pos[0], pos[1], 250, 25))
            screen.blit(font.render("SYSTEM CRITICAL ERROR", True, (255, 255, 255)), (pos[0]+5, pos[1]+2))
        if len(virus_errors) > 100:
            running = False

    pygame.display.flip()

pygame.quit()
sys.exit()
