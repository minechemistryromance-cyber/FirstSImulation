import pygame, pymunk, math, pymunk.pygame_util 

pygame.init()

WIDTH, HEIGHT = 1000, 800
window = pygame.display.set_mode((WIDTH, HEIGHT))

def draw(space, window, draw_options, line):
    window.fill("white")
    # draw_options.surface.fill("white")  # Clear the DrawOptions surface too
    space.debug_draw(draw_options)

    if line: 
        pygame.draw.line(window, "black", line[0], line[1], 3)
    pygame.display.update()



def create_structure(space, width, height):
    BROWN = (139, 69, 19, 100)
    rects = [
        [(600, height - 120), (40, 120), BROWN, 100],
        [(900, height - 120), (40, 120), BROWN, 100],
        [(750, height - 240), (340, 40), BROWN, 150]
    ]

    for pos, size, color, mass in rects:
        body = pymunk.Body()
        body.position = pos
        shape = pymunk.Poly.create_box(body, size, radius = 1)
        shape.color = color
        shape.mass = mass
        shape.elasticity = 0.4
        shape.friction = 0.4
        space.add(body, shape)



def create_swinging_ball(space):
    rotation_center_body = pymunk.Body(body_type=pymunk.Body.STATIC)
    rotation_center_body.position = (300, 270)

    body = pymunk.Body()
    body.position = (300, 300)
    line = pymunk.Segment(body, (0, 0), (255, 0), 5)
    circle = pymunk.Circle(body, 40, (255, 0))
    line.friction = 1
    circle.friction = 1
    line.mass = 8
    circle.mass = 30
    circle.elasticity = 0.95
    rotation_center_joint = pymunk.PinJoint(body, rotation_center_body, (0, 0), (0, 0))
    space.add(circle, line, body, rotation_center_joint)



# drawing the shape/ and setting the body
def create_ball(space, radius, mass, pos):
    body = pymunk.Body(mass, pymunk.moment_for_circle(mass, 0, radius))
    body.position = pos
    shape = pymunk.Circle(body, radius)
    shape.elasticity = 0.9
    shape.friction = 0.4
    shape.color = (255, 0, 0, 100)
    space.add(body, shape)
    return shape

# Distance = √[(x₂ - x₁)² + (y₂ - y₁)²]
def calculate_distance(p1, p2):
    return math.sqrt((p2[0] - p1[0])**2 + (p2[1] - p1[1])**2)

# Angle = atan2(y₂ - y₁, x₂ - x₁)
def calculate_angle(p1, p2):
    return math.atan2(p2[1] - p1[1], p2[0] - p1[0])


# create floor n walls
def create_boundaries(space, width, height):
    rects = [
        [(width/2, height - 10), (width, 20)], #the bottom of the screen (y = 790), spanning the full width
        [(width/2, 10), (width, 20)], # at the top (y = 10), spanning the full width
        [(10, height/2), (20, height)], # on the left side (x = 10), spanning the full height
        [(width - 10, height/2), (20, height)] # on the right side (x = 990), spanning the full height
    ]

# can add more shapes to this body
    for pos, size in rects:
        body = pymunk.Body(body_type=pymunk.Body.STATIC)
        body.position = pos
        shape = pymunk.Poly.create_box(body, size)
        #  elasticity and friction
        shape.elasticity = 0.4
        shape.friction = 0.5
        space.add(body, shape)



def run(window, width, height):
    run = True
    clock = pygame.time.Clock()
    fps = 30
    dt = 1/ fps

    space = pymunk.Space()
    space.gravity = (0, 981)

    create_boundaries(space, width, height)
    create_structure(space, width, height)
    create_swinging_ball(space)

    draw_options = pymunk.pygame_util.DrawOptions(window)

    pressed_pos = None
    ball = None

    while run:
        line = None
        if ball and pressed_pos: 
            line =[pressed_pos, pygame.mouse.get_pos()]



        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                break

            if event.type == pygame.MOUSEBUTTONDOWN:
                if not ball:  # 1 click = create ball
                    pressed_pos = pygame.mouse.get_pos()
                    ball = create_ball(space, 30, 10, pressed_pos)
                else:
                    if pressed_pos: # 2click = apply impluse
                        ball.body.body_type = pymunk.Body.DYNAMIC
                        angle = calculate_angle(*line)
                        force = calculate_distance(*line) * 50
                        fx = math.cos(angle) * force
                        fy = math.sin(angle) * force
                        ball.body.apply_impulse_at_local_point((fx, fy), (0, 0))
                    # access to the body, apply a very quick force(no force in y, and center of the ball)
                        pressed_pos = None
                    else: # 3 click = remove ball
                        space.remove(ball, ball.body)
                        ball = None
                

        draw_options = pymunk.pygame_util.DrawOptions(window)  # Create fresh each frame
        draw(space, window, draw_options, line)
        space.step(dt)
        clock.tick(fps)


if __name__ == "__main__":
    run(window, WIDTH, HEIGHT)
