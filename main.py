import pygame
import pymunk
import pymunk.pygame_util

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
dt = 0

# Physics setup
space = pymunk.Space()
space.gravity = (0, 0)  # No gravity for now, change to (0, 900) for downward gravity
draw_options = pymunk.pygame_util.DrawOptions(screen)

# Create player 1 physics body
mass = 1
radius = 40
moment = pymunk.moment_for_circle(mass, 0, radius)
player1_body = pymunk.Body(mass, moment)
player1_body.position = (screen.get_width() / 2 - 100, screen.get_height() / 2)
player1_shape = pymunk.Circle(player1_body, radius)
player1_shape.elasticity = 0.8  # Bounciness
player1_shape.friction = 0.5
space.add(player1_body, player1_shape)

# Create player 2 physics body
player2_body = pymunk.Body(mass, moment)
player2_body.position = (screen.get_width() / 2 + 100, screen.get_height() / 2)
player2_shape = pymunk.Circle(player2_body, radius)
player2_shape.elasticity = 0.8
player2_shape.friction = 0.5
space.add(player2_body, player2_shape)

# Create walls
static_body = space.static_body
walls = [
    pymunk.Segment(static_body, (0, 0), (1280, 0), 5),  # Top
    pymunk.Segment(static_body, (0, 720), (1280, 720), 5),  # Bottom
    pymunk.Segment(static_body, (0, 0), (0, 720), 5),  # Left
    pymunk.Segment(static_body, (1280, 0), (1280, 720), 5)  # Right
]
for wall in walls:
    wall.elasticity = 0.8
    wall.friction = 0.5
    space.add(wall)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("black")

    # Control player 1 with forces
    keys = pygame.key.get_pressed()
    force = 5000
    if keys[pygame.K_w]:
        player1_body.apply_force_at_local_point((0, -force), (0, 0))
    if keys[pygame.K_s]:
        player1_body.apply_force_at_local_point((0, force), (0, 0))
    if keys[pygame.K_a]:
        player1_body.apply_force_at_local_point((-force, 0), (0, 0))
    if keys[pygame.K_d]:
        player1_body.apply_force_at_local_point((force, 0), (0, 0))
    
    # Control player 2 with forces
    if keys[pygame.K_i]:
        player2_body.apply_force_at_local_point((0, -force), (0, 0))
    if keys[pygame.K_k]:
        player2_body.apply_force_at_local_point((0, force), (0, 0))
    if keys[pygame.K_j]:
        player2_body.apply_force_at_local_point((-force, 0), (0, 0))
    if keys[pygame.K_l]:
        player2_body.apply_force_at_local_point((force, 0), (0, 0))

    # Draw circles at their physics positions
    pygame.draw.circle(screen, "white", (int(player1_body.position.x), int(player1_body.position.y)), radius)
    pygame.draw.circle(screen, "red", (int(player2_body.position.x), int(player2_body.position.y)), radius)

    # Optional: Draw physics debug view
    # space.debug_draw(draw_options)

    # Step the physics simulation
    space.step(1/60.0)

    pygame.display.flip()
    dt = clock.tick(60) / 1000

pygame.quit()