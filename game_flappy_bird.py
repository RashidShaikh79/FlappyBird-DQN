import gymnasium as gym
import flappy_bird_gymnasium
import pygame

# Creating Our env
env = gym.make("FlappyBird-v0", render_mode="human")
state, info = env.reset()
done = False

# Initialize PyGame Keyboard
pygame.init()
screen = pygame.display.get_suraface   # Gym has already created a window

while not done:
    action = 0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True  # Exit the game
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                action = 1  # Flap the bird

    state, reward, terminated, truncated, info = env.step(action)
    env.render()

env.close()