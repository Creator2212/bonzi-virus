import pygame
import sys

pygame.init()
pygame.mixer.init()

# FULLSCREEN
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
WIDTH, HEIGHT = screen.get_size()
pygame.display.set_caption("Bonzi Prototype")

clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 24)

# Ресурси
bonzi_img = pygame.image.load("bonzi-removebg-preview.png").convert_alpha()
bonzi_img = pygame.transform.scale(bonzi_img, (220, 220))

bsod_img = pygame.image.load("DeathScreen_1528185567.png")
bsod_img = pygame.transform.scale(bsod_img, (WIDTH, HEIGHT))

intro_sound = pygame.mixer.Sound("bonzivoice.mp3")
laugh_sound = pygame.mixer.Sound("audio_e1fa2d99_1766920828285.mp3")
glitch_sound = pygame.mixer.Sound("windows-10-usb-sound-effect-made-with-Voicemod.mp3")
error_sound = pygame.mixer.Sound("windows-10-usb-sound-effect-made-with-Voicemod.mp3")

# Стани
INTRO = 0
LAUGH = 1
POPUPS = 2
FREEZE = 3
BSOD = 4

state = INTRO
timer = 0

intro_played = False
laugh_played = False
glitch_played = False
error_played = False

# Фіксована позиція Bonzi
bonzi_x = WIDTH // 2 - 110
bonzi_y = HEIGHT // 2 - 200

def draw_text(text, y):
    render = font.render(text, True, (255, 255, 255))
    rect = render.get_rect(center=(WIDTH // 2, y))
    screen.blit(render, rect)

running = True
while running:
    dt = clock.tick(60)
    timer += dt

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

            if state == INTRO and event.key == pygame.K_SPACE:
                state = LAUGH
                timer = 0

    # FREEZE (фейкове зависання)
    if state == FREEZE:
        if timer > 3000:
            pygame.mouse.set_visible(True)
            state = BSOD
        pygame.display.flip()
        continue

    screen.fill((30, 30, 30))

    # Bonzi завжди на місці
    if state in (INTRO, LAUGH):
        screen.blit(bonzi_img, (bonzi_x, bonzi_y))

    # INTRO
    if state == INTRO:
        draw_text("Привіт, я твій віртуальний помічник, я не вірус.", HEIGHT - 220)
        draw_text("Натисни ПРОБІЛ щоб продовжити користування", HEIGHT - 180)

        if not intro_played:
            intro_sound.play()
            #intro_played = True

    # LAUGH
    elif state == LAUGH:
        draw_text("ХАХАХАХАХАХАХА", HEIGHT - 200)

        if not laugh_played:
            laugh_sound.play()
            laugh_played = True

        if timer > 2000:
            state = POPUPS
            timer = 0

    # POPUPS + GLITCH SOUND x5
    elif state == POPUPS:
        for i in range(12):
            x = (i % 4) * (WIDTH // 4) + 40
            y = (i // 4) * (HEIGHT // 3) + 40
            pygame.draw.rect(screen, (220, 220, 220), (x, y, 260, 160))
            pygame.draw.rect(screen, (0, 0, 0), (x, y, 260, 160), 3)
            title = font.render("Error", True, (0, 0, 0))
            screen.blit(title, (x + 10, y + 10))

        if not glitch_played:
            glitch_sound.play(loops=4)  # 1 + 4 = 5 разів
            glitch_played = True

        if timer > 2500:
            state = FREEZE
            timer = 0
            pygame.mouse.set_visible(False)

    # BSOD
    elif state == BSOD:
        screen.blit(bsod_img, (0, 0))

        if not error_played:
            error_sound.play()
            error_played = True

    pygame.display.flip()

pygame.quit()
sys.exit()
