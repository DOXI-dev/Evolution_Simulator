# This code is partially old so there might be different writing styles

import matplotlib.pyplot as plt
import pygame
import pygame_gui
import random

WIDTH = 1000
HEIGHT = 800
FPS = 60
STATS_INTERVAL = 60

INITIAL_POP = 20
SPEED = 1
VISIBILITY = 75
SIZE = 7
LIFE = 1000

INITIAL_FOOD = 40
FOOD_SPAWN_RATE = 0.1
FOOD_SIZE = 3
FOOD_ENERGY = 50

INITIAL_ENERGY = 100
REPRODUCE_THRESHOLD = 200
REPRODUCE_COST = 100

BASE_ENERGY_COST = 0.05
SPEED_COST_MULTIPLIER = 0.02
VISIBILITY_COST_MULTIPLIER = 0.001
SIZE_COST_MULTIPLIER = 0.005

MIN_SPEED = 0.5
MIN_VISIBILITY = 10
MIN_SIZE = 3
MIN_LIFE = 50

MUTATION_CHANCE = 0.1
MUTATION_SPEED = 0.5
MUTATION_VISIBILITY = 10
MUTATION_SIZE = 1
MUTATION_LIFE = 50

# Functions
# Distance utility
def distance(a, b):
    return ((a.x - b.x) ** 2 + (a.y - b.y) ** 2) ** 0.5

#classes
#Creature
class Creature:
    def __init__(self, x=None, y=None, gen=1, spd=SPEED, vis=VISIBILITY, size=SIZE, life=LIFE):
        self.x = x if x is not None else random.randint(0, WIDTH)
        self.y = y if y is not None else random.randint(0, HEIGHT)
        self.generation = gen

        if x is not None: #mutations
            if random.random() < MUTATION_CHANCE: #randomness in mutation
                self.speed = max(MIN_SPEED, spd + random.uniform(-MUTATION_SPEED, MUTATION_SPEED))
            else:
                self.speed = spd

            if random.random() < MUTATION_CHANCE:
                self.visibility_radius = max(MIN_VISIBILITY, vis + random.randint(-MUTATION_VISIBILITY, MUTATION_VISIBILITY))
            else:
                self.visibility_radius = vis

            if random.random() < MUTATION_CHANCE:
                self.radius = max(MIN_SIZE, size + random.randint(-MUTATION_SIZE, MUTATION_SIZE))
            else:
                self.radius = size

            if random.random() < MUTATION_CHANCE:
                self.max_age = max(MIN_LIFE, life + random.randint(-MUTATION_LIFE, MUTATION_LIFE))
            else:
                self.max_age = life
        else:
            self.speed = spd
            self.visibility_radius = vis #adds the vision to the small creatures
            self.radius = size
            self.max_age = life

        self.energy = INITIAL_ENERGY
        self.age = 0
        self.change_x = 0
        self.change_y = 0
        self.color = (int(min(255, self.speed * 100)), 50, int(max(0, 255 - self.speed * 100))) #becomes red if the creature becomes faster

    def draw(self, surface):
        #draw the vision
        visibility_surface = pygame.Surface((self.visibility_radius * 2, self.visibility_radius * 2), pygame.SRCALPHA)
        visibility_color = (100, 100, 100, 50)

        pygame.draw.circle(visibility_surface, visibility_color, (self.visibility_radius, self.visibility_radius), self.visibility_radius)
        surface.blit(visibility_surface, (self.x - self.visibility_radius, self.y - self.visibility_radius))

        #draw the creature
        pygame.draw.circle(surface, self.color, (self.x, self.y), self.radius)

    def move(self, total_food):
        #go to the food if reaches visibility
        target = None
        min_distance = self.visibility_radius

        for food in total_food:
            dist = distance(self, food)

            if dist < min_distance + food.radius:
                min_distance = dist
                target = food

        if target:
            if target.x > self.x:
                self.x += self.speed
            elif target.x < self.x:
                self.x -= self.speed

            if target.y > self.y:
                self.y += self.speed
            elif target.y < self.y:
                self.y -= self.speed

        else:
            #random movement
            if random.random() < 0.05:
                self.change_x += random.uniform(-self.speed, self.speed)
                self.change_y += random.uniform(-self.speed, self.speed)

            self.change_x *= 0.99
            self.change_y *= 0.99

            self.x += self.change_x
            self.y += self.change_y

        # go to the opposite border if reaches screen limit
        if self.x <= 0:
            self.x = WIDTH
        elif self.x >= WIDTH:
            self.x = 0

        if self.y <= 0:
            self.y = HEIGHT
        elif self.y >= HEIGHT:
            self.y = 0

        self.energy -= (BASE_ENERGY_COST + (self.speed**2 * SPEED_COST_MULTIPLIER) + (self.visibility_radius * VISIBILITY_COST_MULTIPLIER) + (self.radius * SIZE_COST_MULTIPLIER)) #the visibility, the speed, and the size costs energy
        self.age += 1

#food
class Food:
    def __init__(self):
        self.x = random.randint(0, WIDTH)
        self.y = random.randint(0, HEIGHT)
        self.radius = FOOD_SIZE
        self.color = (0, 255, 100)

    def draw(self, surface):
        #draw the food
        pygame.draw.circle(surface, self.color, (self.x, self.y), self.radius)

# Class for the user interface
class UI:
    def __init__(self):
        self.left = 50
        self.top = 50

        # Set menu rectangle
        self.rect = pygame.Rect((self.left, self.top), (WIDTH - 100, HEIGHT - 100))
        self.overlay = pygame.Surface(self.rect.size, pygame.SRCALPHA)
        pygame.draw.rect(self.overlay, (20, 20, 20, 100), (0, 0, self.rect.width, self.rect.height), border_radius=20)

        # Set menu title
        self.title_font = pygame.font.Font(None, 70)
        self.title = self.title_font.render("Evolution Simulator", True, (255, 255, 255))
        self.title_rect = self.title.get_rect(centerx=self.rect.centerx, centery=self.top + 50)

        # Set menu options
        self.option_font = pygame.font.Font(None, 30)
        self.options = {
            "Initial Population": INITIAL_POP,
            "Initial Food": INITIAL_FOOD,
            "Food Spawn Rate": FOOD_SPAWN_RATE,
            "Food Energy": FOOD_ENERGY,
            "Initial Energy": INITIAL_ENERGY,
            "Mutation Chance": MUTATION_CHANCE,
            "Initial Speed": SPEED,
            "Initial Visibility": VISIBILITY,
            "Initial Size": SIZE,
            "Initial Lifespan": LIFE,
            "Reproduce Threshold": REPRODUCE_THRESHOLD,
            "Reproduce Cost": REPRODUCE_COST,
        }
        self.entry_boxes = {}

        # Set start button
        self.start_font = pygame.font.Font(None, 60)
        self.start = self.start_font.render("START", True, (255, 255, 255))
        self.start_rect = self.start.get_rect(centerx=self.rect.centerx, centery=self.rect.height)

    # Draw menu
    def draw(self, surface, manager):
        surface.blit(self.overlay, self.rect)
        surface.blit(self.title, self.title_rect)

        # Draw menu options
        cols, rows = 2, 6
        keys = list(self.options.keys())

        for col in range(cols):
            for row in range(rows):
                x = self.rect.left + self.rect.width / 4 + self.rect.width / 2 * col
                y = self.rect.top + 75 + (self.rect.height - 150) / 12 + (self.rect.height - 150) / 6 * row
                i = col * 6 + row

                option = self.option_font.render(keys[i] + ":", True, (255, 255, 255))
                option_rect = option.get_rect(midright=(x, y))
                surface.blit(option, option_rect)

                if keys[i] not in self.entry_boxes:
                    box = pygame_gui.elements.UITextEntryLine(relative_rect=pygame.Rect((x + 5, y - 20), (100, 40)), manager=manager)
                    box.set_text(str(self.options[keys[i]]))
                    self.entry_boxes[keys[i]] = box

        surface.blit(self.start, self.start_rect)

# setup
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
manager = pygame_gui.UIManager((WIDTH, HEIGHT))
pygame.display.set_caption("Evolution")
running = True
start = False

#loop
clock = pygame.time.Clock()
population = [] #creation of the population list which contains every creature
total_food = [] #creation of the food list which contains the food
menu_pop = [Creature() for _ in range(10)]
menu_food = [Food() for _ in range(15)]
ui = UI()

#dictionnary to create stats after finishing the simulation
stats = {
    "gen": [],
    "pop": [],
    "spd": [],
    "vis": [],
    "size": [],
    "age": [],
    "death_age": []
}
deaths = []

tick_count = 0

while running:
    if WIDTH != screen.get_width() or HEIGHT != screen.get_height():
        WIDTH = screen.get_width()
        HEIGHT = screen.get_height()
        manager.set_window_resolution((WIDTH, HEIGHT))
        manager.clear_and_reset()
        ui = UI()

    screen.fill((30, 30, 30)) #delete all
    dt = clock.tick(FPS) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if not start and event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and ui.start_rect.collidepoint(event.pos):
            start = True
            INITIAL_POP = int(ui.entry_boxes["Initial Population"].get_text())
            INITIAL_FOOD = int(ui.entry_boxes["Initial Food"].get_text())
            FOOD_SPAWN_RATE = float(ui.entry_boxes["Food Spawn Rate"].get_text())
            FOOD_ENERGY = int(ui.entry_boxes["Food Energy"].get_text())
            INITIAL_ENERGY = int(ui.entry_boxes["Initial Energy"].get_text())
            MUTATION_CHANCE = float(ui.entry_boxes["Mutation Chance"].get_text())
            INITIAL_SPEED = float(ui.entry_boxes["Initial Speed"].get_text())
            INITIAL_VIS = int(ui.entry_boxes["Initial Visibility"].get_text())
            INITIAL_SIZE = int(ui.entry_boxes["Initial Size"].get_text())
            INITIAL_LIFESPAN = int(ui.entry_boxes["Initial Lifespan"].get_text())
            REPRODUCE_THRESHOLD = int(ui.entry_boxes["Reproduce Threshold"].get_text())
            REPRODUCE_COST = int(ui.entry_boxes["Reproduce Cost"].get_text())
            population = [Creature(spd=INITIAL_SPEED, vis=INITIAL_VIS, size=INITIAL_SIZE, life=INITIAL_LIFESPAN) for _ in range(INITIAL_POP)]
            total_food = [Food() for _ in range(INITIAL_FOOD)]

            manager.clear_and_reset()

        manager.process_events(event)

    if start:
        nursery = []

        for creature in population: #draw the position and move the creatures
            creature.draw(screen)
            creature.move(total_food)

            if creature.energy > REPRODUCE_THRESHOLD: #reproduction
                creature.energy -= REPRODUCE_COST
                nursery.append(Creature(creature.x, creature.y, gen = creature.generation + 1, spd=creature.speed, vis=creature.visibility_radius, size=creature.radius, life=creature.max_age))

            for food in total_food:
                if distance(creature, food) < (creature.radius + food.radius): #if the creature touches the food, delete the food from the list
                    creature.energy += FOOD_ENERGY
                    total_food.remove(food)
                    break

        population.extend(nursery)

        for food in total_food: #draw the position of the food
            food.draw(screen)

        deaths.extend([c.age for c in population if not (c.energy > 0 and c.age < c.max_age)]) #save the deaths
        population = [c for c in population if c.energy > 0 and c.age < c.max_age] #remove the creature if it has mo more energy or is too old

        if random.random() < FOOD_SPAWN_RATE: #random food each tick
            total_food.append(Food())

        #create stats
        if tick_count % STATS_INTERVAL == 0 and len(population) > 0:
            current_gen = max(c.generation for c in population)

            #average calculation
            avg_spd = sum(c.speed for c in population) / len(population)
            avg_vis = sum(c.visibility_radius for c in population) / len(population)
            avg_size = sum(c.radius for c in population) / len(population)
            avg_age = sum(c.age for c in population) / len(population)

            #save
            stats["gen"].append(current_gen)
            stats["pop"].append(len(population))
            stats["spd"].append(avg_spd)
            stats["vis"].append(avg_vis)
            stats["size"].append(avg_size)
            stats["age"].append(avg_age)

            #death average age calculation
            if deaths:
                stats["death_age"].append(sum(deaths) / len(deaths))
                deaths = []
            else:
                if stats["death_age"]:
                    stats["death_age"].append(stats["death_age"][-1])
                else:
                    stats["death_age"].append(0)
        tick_count += 1

    else:
        # Make a background simulation
        for food in menu_food:
            food.draw(screen)

        for creature in menu_pop:
            creature.draw(screen)
            creature.move(menu_food)
            creature.energy = 100
            creature.age = 0

            for food in menu_food:
                if distance(creature, food) < (creature.radius + food.radius):
                    menu_food.remove(food)
                    menu_food.append(Food())
                    break

        # Draw UI
        ui.draw(screen, manager)
        manager.update(dt)
        manager.draw_ui(screen)

    pygame.display.update()

pygame.quit()

if start:
    #display the graphic
    fig, axs = plt.subplots(3, 2, figsize=(12, 10))
    fig.suptitle('Evolution graphs', fontsize=16)

    #population
    axs[0, 0].plot(stats["pop"], color='black')
    axs[0, 0].set_title("Total population")
    axs[0, 0].set_xlabel("Generation")

    #speed
    axs[0, 1].plot(stats["spd"], color='red')
    axs[0, 1].set_title("Average speed")
    axs[0, 1].set_xlabel("Generation")

    #vision
    axs[1, 0].plot(stats["vis"], color='green')
    axs[1, 0].set_title("Average vision")
    axs[1, 0].set_xlabel("Generation")

    #size
    axs[1, 1].plot(stats["size"], color='blue')
    axs[1, 1].set_title("Average size")
    axs[1, 1].set_xlabel("Generation")

    #age
    axs[2, 0].plot(stats["age"], color='orange')
    axs[2, 0].set_title("Average age")
    axs[2, 0].set_xlabel("Generation")

    #death age
    axs[2, 1].plot(stats["death_age"], color='purple')
    axs[2, 1].set_title("Average death age")
    axs[2, 1].set_xlabel("Generation")

    plt.tight_layout()
    plt.show()