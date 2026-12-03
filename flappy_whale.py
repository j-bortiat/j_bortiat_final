'''
Flappy whale Game
Julia Bortiatynski
PYTHON
11/20/2026


I used AI to help find library items and figure out how to use pygame. It guided me in creating this project.

This game uses physics- gravity and velocity- to maintain character inertia unless the player presses space or left clicks



'''



#========== IMPORTS ============
import pygame #creates game window, draws images + shapes, keyboard actions, sounds, collisions
import random #for pipes
import sys #system library for terming program when player closes game


#Initialize all pygame modules
pygame.init()



# ================ GAME WINDOW ======================
WIDTH = 500
HEIGHT = 690
#Display module, .set_mode creates display window w/ chosen dimensions
#Needs to be a tuple for width and height
screen = pygame.display.set_mode((WIDTH, HEIGHT))  #Creates the game window. 500x700

#set_caption for window name
pygame.display.set_caption("flappy whale") #This is the title at top the window

#clock object to control fps, might change for diffuculty modes
clock = pygame.time.Clock()  #Controls how fast the game runs
#font for title + count + game-over
font = pygame.font.Font(None, 100)  #Creates a font for the score and messages.



#================= GRAPHICS =======================
background = pygame.image.load("background.jpg") #assign background to galaxy image
background = pygame.transform.scale(background, (WIDTH, HEIGHT)) #resize image to fit window size
#stored as R, G, B for red, green, blue from 0(black) to 255(white)
MAGENTA = (100, 0, 100) #for pipe
PURPLE = (50, 0, 100) #for pipe
WHITE = (255,255,255)
#whale
whale_image = pygame.image.load("whale.png").convert_alpha()
whale_image = pygame.transform.scale(whale_image, (100, 80))



# ================== WHALE PHYSICS ===================
# x increases as you move right, y increases as you move down
whale_x = 100 #whale starts 100 pixels from left side of window
whale_y = HEIGHT // 2 #and halfway down the screen (1/2 the height)
whale_radius = 15
whale_velocity = 0 #not moving up or down
gravity = 0.45 #will increase velocity with every update
flap_strength = -8 #how strongly whale will move upward (negative because -y is upward)



# ============== PIPE STUFF ========================

pipe_width = 75 # 75 pixels wide
pipe_gap = 170 #smaller makes game harder
pipe_speed = 5 #how fast pipes come
pipes = [] #place holder for pipes, stores all pipes currently on screen

#pygame.USEREVENT lets you create custom event
SPAWN_PIPE = pygame.USEREVENT + 1  #SPAWN_PIPE is custome event & +1 is it's event number
#Every 1.5s, send SPAWN_PIPE to event queue
pygame.time.set_timer(SPAWN_PIPE, 1500)  #Sends a pipe-spawn event every 1.5 seconds (1500 ms)



# ===================== STARTING DEFAULTS ======================
score = 0
game_over = False
started = False



# =================== FUNCTIONS =======================
def create_pipe():
    #Create a top pipe and a bottom pipe with a gap between them
    gap_center = random.randint(190, HEIGHT - 190) # (a, b) random whole number from a to b inclusive
    top_height = gap_center - pipe_gap // 2
    bottom_y = gap_center + pipe_gap // 2

    return [
        pygame.Rect(WIDTH, 0, pipe_width, top_height), #creates a rectangle as the top of the pipe
        pygame.Rect(WIDTH, bottom_y, pipe_width, HEIGHT - bottom_y), # creates rectangular bottom pipe
        #Now, false mean player not scored yet, true if they already scored
        False  #Tracks whether this pair has already added to the score.
    ]

def reset_game():
    #Reset the whale, pipes, score, and game state
    global whale_y, whale_velocity, pipes, score, game_over, started
    #resets character, pipes, and score
    whale_y = HEIGHT // 2
    whale_velocity = 0 #make sure the whale doesn't keep the falling velocity
    pipes = [] #removes pipes
    score = 0 #takes global score and resets it
    game_over = False #player not lost
    started = False #player not started playing yet


def draw_whale():
        #Draw the whale using simple shapes, so no image file is needed
        #blit() copies one image onto another surface - idk what that means
        screen.blit(whale_image, 
                    (
                    whale_x - whale_image.get_width() // 2, #center it without having to change the hard code everytime I change the whale's size
                    whale_y - whale_image.get_height() // 2
                    )
        )


def draw_pipes():
    #Draw all pipe rectangles
    #loop through pipes
    for pipe in pipes:
        #seperate top and bottom and assign
        top_pipe, bottom_pipe = pipe[0], pipe[1]
        #draw the pipes
        pygame.draw.rect(screen, PURPLE, top_pipe) #(surface, color, rectangle), screen is where to draw the rectangle
        pygame.draw.rect(screen, PURPLE, bottom_pipe)
        # Different edges make them more pretty
        pygame.draw.rect(screen, MAGENTA, top_pipe, 4)
        pygame.draw.rect(screen, MAGENTA, bottom_pipe, 4)


def show_message(main_text, smaller_text):
    #Display a centered message
    #main_furface is used since pygame needs to turn text into a surface before it can dispay (blit())
    main_surface = font.render(main_text, True, WHITE) #(text, antialias, color), True smooths the edges of the letters
    small_font = pygame.font.Font(None, 28)
    #render turns small_surface into an image
    small_surface = small_font.render(smaller_text, True, WHITE)
    #Now that you have 2 text images, display them
    screen.blit(
        main_surface,
        #middle of screen, 1/2 text's width, subtracting them centers the text horizontally
        (WIDTH // 2 - main_surface.get_width() // 2, HEIGHT // 2 - 50)
    )
    screen.blit(
        small_surface,
        (WIDTH // 2 - small_surface.get_width() // 2, HEIGHT // 2 + 10) #10 pixels below center
    )


# ================== MAIN LOOP ======================

while True:
    #Check for events(key presses and closing window)
    for event in pygame.event.get():  #Gets the events waiting in event queue
        if event.type == pygame.QUIT:  # If x'ed out
            pygame.quit()  #shut down Pygame modules
            sys.exit()  #End Python program

        #check for spawn pipe event. make sure game isn't over, and pipes only appear once the game starts (you hit space or Lclick)
        if event.type == SPAWN_PIPE and started and not game_over:
            pipes.append(create_pipe())

        #if mouse click was detected
        if event.type == pygame.MOUSEBUTTONDOWN:
            #if  
            if event.button == 1:
                #gameplay can begin
                started = True
                #flap
                whale_velocity = flap_strength
        #if keyboard key is clicked
        if event.type == pygame.KEYDOWN:
            #if it was the space key
            if event.key == pygame.K_SPACE:
                #if game is over
                if game_over:
                    #space will reset game
                    reset_game()
                else:
                    # game play can begin
                    started = True
                    #flap!
                    whale_velocity = flap_strength
            # if r is clicked, restart game
            if event.key == pygame.K_r and game_over:
                reset_game()

    
    # ================ UPDATE GAME OBJECTS ==============
    #game objects move only when started is true and game_over is false
    if started and not game_over:
        #add gravity to velocity (go downward)
        whale_velocity += gravity
        whale_y += whale_velocity

        #Move each pipe to the left
        #for each pipe
        for pipe in pipes:
            #top of pipe H position moves pipe_speed to the left
            pipe[0].x -= pipe_speed
            #same for bottom of pipe
            pipe[1].x -= pipe_speed

            #Add one point after the whale passes a pipe pair
            #pipe[2] was called as False (whether pair has already earned a point)
            #So, if pipe hasn't been scored and the pipe's top right edge is to the left of the whale
            if not pipe[2] and pipe[0].right < whale_x:
                #then increment score
                score += 1
                #the score was accounted for
                pipe[2] = True

        #Remove pipes that have moved completely off the screen
        # if the right edge of the top pipe is greater than 0 then pipe is still visible
        #Basically, keep it if it is still visible
        pipes = [pipe for pipe in pipes if pipe[0].right > 0]

        #If whale hits the top or bottom of the window.
        if whale_y - whale_radius <= 0 or whale_y + whale_radius >= HEIGHT:
            game_over = True

        #Make a rectangle around the whale for collision checking.
        whale_rect = pygame.Rect(
            whale_x - whale_radius,
            int(whale_y) - whale_radius,
            whale_radius * 2,
            whale_radius * 2
        )

        #Check whether the whale hits either pipe.
        for pipe in pipes:
            if whale_rect.colliderect(pipe[0]) or whale_rect.colliderect(pipe[1]):
                game_over = True

    #================== DRAW IT ========================

    #draw the background starting from the top L corner
    screen.blit(background, (0, 0))

    draw_pipes()
    draw_whale()
    #render then display text
    score_surface = font.render(str(score), True, WHITE)
    screen.blit(score_surface, (WIDTH // 2 - score_surface.get_width() // 2, 30))
    #if player has not started and game has not ended, display message
    if not started and not game_over:
        show_message("FLAPPY whale", "Press SPACE or LEFTCLICK to start")
    #if game over is true, display message
    if game_over:
        show_message("GAME OVER", "Press SPACE or R to play again")
    pygame.display.flip()  #updates the window so the new drawing appears
    clock.tick(60)  #Limit the game to 60 frames per second