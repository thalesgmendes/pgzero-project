class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.next_x = x
        self.next_y = y
        self.dx = 0
        self.dy = 0
        self.image = "hero0024"
        self.current_frame = 0
        self.idle_animations = ["hero0024", "hero0026"]
        self.walk_animations = ["hero0080", "hero0026", "hero0053"]
        self.is_moving = False
        self.idle_frame_count = 0
        self.frame_count = 0

    def move(self):
        speed = 2

        dx = self.next_x - self.x
        dy = self.next_y - self.y
        distance = (dx**2 + dy**2) ** 0.5

        if distance < 1.5:
            self.is_moving = False
            return

        self.x += speed * (dx / distance)
        self.y += speed * (dy / distance)
        self.is_moving = True
        self.update_animations()

    def update_animations(self):
        self.frame_count += 1
        if self.frame_count % 10 == 0:
            self.current_frame = (self.current_frame + 1) % len(self.walk_animations)
            self.image = self.walk_animations[self.current_frame]

    def stopped(self):
        if not self.is_moving:
            self.idle_frame_count += 1
            if self.idle_frame_count % 40 == 0:
                self.current_frame = (self.current_frame + 1) % len(
                    self.idle_animations
                )
                self.image = self.idle_animations[self.current_frame]


class Enemy:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.speed = 1
        self.min_width = x - 50
        self.min_height = y - 50
        self.max_width = x + 50
        self.max_height = y + 50
        self.direction_x = 1
        self.direction_y = 0
        self.current_frame = 0
        self.frame_count = 0
        self.image = "monster0079"
        self.walk_animations = ["monster0079", "monster0080"]

    def move(self):
        self.x += self.speed * self.direction_x
        self.y += self.speed * self.direction_y

        if self.x >= self.max_width:
            self.x = self.max_width
            self.direction_x, self.direction_y = 0, 1

        if self.y >= self.max_height:
            self.y = self.max_height
            self.direction_x, self.direction_y = -1, 0

        if self.x <= self.min_width:
            self.x = self.min_width
            self.direction_x, self.direction_y = 0, -1

        if self.y <= self.min_height and self.x < self.max_width:
            self.y = self.min_height
            self.direction_x, self.direction_y = 1, 0

        self.update_animations()

    def update_animations(self):
        self.frame_count += 1
        if self.frame_count % 20 == 0:
            self.current_frame = (self.current_frame + 1) % len(self.walk_animations)
            self.image = self.walk_animations[self.current_frame]
