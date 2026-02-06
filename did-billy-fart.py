import sys
import pygame

def main():
    pygame.init()

    width, height = 800, 480
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Pygame Demo")

    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 48)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((20, 20, 30))
        text = font.render("Billy farted =D", True, (250, 250, 250))
        screen.blit(text, (40, 40))

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
