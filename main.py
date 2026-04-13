import pygame

pygame.init()

screen_width = 750
screen_height = 750

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('Midnight Path')

tile_size = 50
game_over = 0

# Muat gambar
moon_img = pygame.image.load('img/moon.png')
bg_img = pygame.image.load('img/bg.png')
restart_img = pygame.image.load('img/restart.png')
win_img = pygame.image.load('img/win.png')

# Player
class Player():

    def __init__(self, x, y):
        self.reset(x, y)

    def update(self, game_over):
        dx = 0
        dy = 0

        if game_over == 0:

            key = pygame.key.get_pressed()
            if key[pygame.K_SPACE] and self.jumped == False:
                self.vel_y = -15
                self.jumped = True

            if key[pygame.K_LEFT]:
                dx -= 5
                self.img = self.img_left
            if key[pygame.K_RIGHT]:
                dx += 5
                self.img = self.img_right

            # Gravitasi
            self.vel_y += 1
            if self.vel_y > 10:
                self.vel_y = 10
            dy += self.vel_y

            # Cek tabrakan (Collision)
            for tile in world.tile_list:
                if tile[1].colliderect(self.rect.x + dx, self.rect.y, self.width, self.height):
                    dx = 0
                if tile[1].colliderect(self.rect.x, self.rect.y + dy, self.width, self.height):
                    if self.vel_y < 0:
                        dy = tile[1].bottom - self.rect.top
                        self.vel_y = 0
                    elif self.vel_y >= 0:
                        dy = tile[1].top - self.rect.bottom
                        self.vel_y = 0
                        self.jumped = False

            # Collision Enemy
            if pygame.sprite.spritecollide(self, hantu_group, False):
                game_over = -1

            # Collision Lava
            if pygame.sprite.spritecollide(self, lava_group, False):
                game_over = -1

            # Collision Exit
            if pygame.sprite.spritecollide(self, exit_group, False):
                game_over = 1

            self.rect.x += dx
            self.rect.y += dy

            # Batas Kiri
            if self.rect.left < 0:
                self.rect.left = 0
            # Batas Kanan
            if self.rect.right > screen_width:
                self.rect.right = screen_width

        screen.blit(self.img, self.rect)

        return game_over

    def reset(self, x, y):
        img = pygame.image.load('img/char.png')
        self.img_right = pygame.transform.scale(img, (40, 40))
        self.img_left = pygame.transform.flip(self.img_right, True, False)
        self.img = self.img_right

        self.rect = self.img.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.width = self.img.get_width()
        self.height = self.img.get_height()
        self.vel_y = 0
        self.jumped = False

# Enemy
class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        img = pygame.image.load('img/hantu.png')
        self.image_right = pygame.transform.scale(img, (tile_size, tile_size))
        self.image_left = pygame.transform.flip(self.image_right, True, False)
        self.image = self.image_right
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.move_direction = 1
        self.move_counter = 0

    def update(self):
        self.rect.x += self.move_direction
        self.move_counter += 1

        if abs(self.move_counter) > 50:
            self.move_direction *= -1
            self.move_counter *= -1

        if self.move_direction == -1:
            self.image = self.image_right
        else:
            self.image = self.image_left

# Lava
class Lava(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        img = pygame.image.load('img/lava.png')
        self.image = pygame.transform.scale(img, (tile_size, tile_size // 2))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.move_direction = 1
        self.move_counter = 0

# Exit
class Exit(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        img = pygame.image.load('img/exit.png')
        self.image = pygame.transform.scale(img, (100, 100))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y - 25

# World
class World():
    def __init__(self, data):
        self.tile_list = []
        dirt_img = pygame.image.load('img/tanah.png')
        grass_img = pygame.image.load('img/rumput.png')
        l_grass_img = pygame.image.load('img/kiri.png')
        r_grass_img = pygame.image.load('img/kanan.png')

        row_count = 0
        for row in data:
            col_count = 0
            for tile in row:
                if tile == 1:
                    img = pygame.transform.scale(dirt_img, (tile_size, tile_size))
                    img_rect = img.get_rect()
                    img_rect.x = col_count * tile_size
                    img_rect.y = row_count * tile_size
                    self.tile_list.append((img, img_rect))
                if tile == 2:
                    img = pygame.transform.scale(grass_img, (tile_size, tile_size))
                    img_rect = img.get_rect()
                    img_rect.x = col_count * tile_size
                    img_rect.y = row_count * tile_size
                    self.tile_list.append((img, img_rect))
                if tile == 3:
                    img = pygame.transform.scale(l_grass_img, (tile_size, tile_size))
                    img_rect = img.get_rect()
                    img_rect.x = col_count * tile_size
                    img_rect.y = row_count * tile_size
                    self.tile_list.append((img, img_rect))
                if tile == 4:
                    img = pygame.transform.scale(r_grass_img, (tile_size, tile_size))
                    img_rect = img.get_rect()
                    img_rect.x = col_count * tile_size
                    img_rect.y = row_count * tile_size
                    self.tile_list.append((img, img_rect))
                if tile == 5:
                    hantu = Enemy(col_count * tile_size, row_count * tile_size + 15)
                    hantu_group.add(hantu)
                if tile == 6:
                    lava = Lava(col_count * tile_size, row_count * tile_size + (tile_size // 2))
                    lava_group.add(lava)
                if tile == 7:
                    exit = Exit(col_count * tile_size, row_count * tile_size + (tile_size // 2))
                    exit_group.add(exit)
                col_count += 1
            row_count += 1

    def draw(self):
        for tile in self.tile_list:
            screen.blit(tile[0], tile[1])

# Button
class Button():
    def __init__(self, x, y, image):
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.clicked = False

    def draw(self):
        action = False

        pos = pygame.mouse.get_pos()

        if self.rect.collidepoint(pos):
            if pygame.mouse.get_pressed()[0] == 1 and self.clicked == False:
                action = True
                self.clicked = True

            if pygame.mouse.get_pressed()[0] == 0:
                self.clicked = False

        screen.blit(self.image, self.rect)

        return action

world_data = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 7, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 2, 2, 4],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 3, 4, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [3, 4, 0, 5, 0, 3, 4, 0, 0, 0, 0, 0, 0, 0, 0],
    [1, 1, 2, 2, 2, 1, 1, 4, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 2, 4, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 2],
    [0, 0, 0, 0, 0, 0, 3, 2, 2, 2, 4, 0, 3, 1, 1],
    [2, 2, 2, 2, 2, 2, 1, 1, 1, 1, 1, 6, 1, 1, 1],
]

player = Player(100, screen_height - 100)

hantu_group = pygame.sprite.Group()
lava_group = pygame.sprite.Group()
exit_group = pygame.sprite.Group()

world = World(world_data)

restart_button = Button(screen_width // 2 -375, screen_height // 2 - 375, restart_img)
win_button = Button(screen_width // 2 -375, screen_height // 2 - 375, win_img)

run = True
while run:

    screen.blit(bg_img, (0, 0))
    screen.blit(moon_img, (100, 50))

    world.draw()

    if game_over == 0:
        hantu_group.update()

    hantu_group.draw(screen)
    lava_group.draw(screen)
    exit_group.draw(screen)

    game_over = player.update(game_over)

    # Jika Kalah
    if game_over == -1:
        if restart_button.draw():
            player.reset(100, screen_height - 100)
            game_over = 0

        # Jika Menang
    if game_over == 1:
        img_rect = win_img.get_rect(center=(screen_width // 2, screen_height // 2))
        screen.blit(win_img, img_rect)
        if win_button.draw():
            player.reset(100, screen_height - 100)
            game_over = 0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    pygame.display.update()

pygame.quit()