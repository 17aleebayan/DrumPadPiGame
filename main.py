import pygame
import sys
# Initialize
pygame.init()
# Window setup
WIDTH, HEIGHT = 1200, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🥁 Drum Pad Soundboard with Volume Control")

# Load drum image
drum_image = pygame.image.load('images/drum.png')
drum_image = pygame.transform.scale(drum_image, (300, 200))

# Font
font = pygame.font.SysFont('Arial', 24, bold=True)

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 120, 255)
DARK_BLUE = (0, 90, 200)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)

# Drum sounds dictionary
drum_data = {
    'K': ('kick', 'sounds/kick.mp3'),
    'W': ('wait', 'sounds/wait.mp3'),
    'T': ('tech', 'sounds/tech.mp3'),
    'N': ('noise', 'sounds/noise.mp3'),
    'S': ('snar', 'sounds/snar.wav'),
    'B': ('beat', 'sounds/beat.mp3'),
    'M': ('mix', 'sounds/mix.wav'),
    'A': ('amen', 'sounds/amen.mp3'),
}

# Load and store pygame Sound objects
for key in drum_data:
    label, path = drum_data[key]
    sound=pygame.mixer.Sound(path)
    drum_data[key] = (label,sound)

# Volume slider setup
slider_rect = pygame.Rect(395, 350, 400, 20)  # background line
handle_rect = pygame.Rect(580, 350, 10, 22)  # handle
dragging=False
volume = 0.5  # initial volume (50%)

# Apply initial volume
for key in drum_data:
    drum_data[key][1].set_volume(volume)

# Button positions
button_rects = {}
start_x = 1
for i, key in enumerate(drum_data):
    rect = pygame.Rect(start_x + i * 150, 420, 95, 50,)
    button_rects[key] = rect

# Flags
dragging = False

# Main loop
running = True
while running:
    screen.fill(WHITE)

    # Draw drum image
    screen.blit(drum_image, (WIDTH // 2 - 150, 50))

    # Draw volume slider
    pygame.draw.rect(screen, GRAY, slider_rect)
    pygame.draw.rect(screen, BLUE, handle_rect)
    vol_label = font.render(f'Volume: {int(volume * 100)}%', True, BLACK)
    screen.blit(vol_label, (slider_rect.x, slider_rect.y - 30))

    # Draw sound buttons
    mouse_pos = pygame.mouse.get_pos()
    for key, rect in button_rects.items():
        color = DARK_BLUE if rect.collidepoint(mouse_pos) else BLUE
        pygame.draw.rect(screen, color, rect, border_radius=4)
        label = font.render(f"{key} - {drum_data[key][0]}", True, WHITE)
        screen.blit(label, (rect.x + 9, rect.y + 15))

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            if handle_rect.collidepoint(event.pos):
                dragging = True
            for key, rect in button_rects.items():
                if rect.collidepoint(event.pos):
                    drum_data[key][1].play()

        elif event.type == pygame.MOUSEBUTTONUP:
            dragging = False

        elif event.type == pygame.MOUSEMOTION:
            if dragging:
                new_x = max(slider_rect.x, min(event.pos[0], slider_rect.x + slider_rect.width))
                handle_rect.x = new_x - handle_rect.width // 2
                volume = (handle_rect.centerx - slider_rect.x) / slider_rect.width
                for key in drum_data:
                    drum_data[key][1].set_volume(volume)

        elif event.type == pygame.KEYDOWN:
            key_pressed = pygame.key.name(event.key).upper()
            if key_pressed in drum_data:
                drum_data[key_pressed][1].play()

    pygame.display.update()

pygame.quit()
sys.exit()