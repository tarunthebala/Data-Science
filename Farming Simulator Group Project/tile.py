import os

import pygame

GRASS = 0
SOIL = 1
SEEDED = 2
SPROUT = 3
GROWING = 4
MATURE = 5
DEAD = 6

ROCK = "rock"
MARKET = "market"

ROCK_COLOR = (120, 120, 120)
ASSET_DIR = os.path.dirname(os.path.abspath(__file__))
_tile_images = {}
_crop_images = {}



def load_tile_images(size):
    """Load and scale farm tiles and crop images."""
    global _tile_images, _crop_images

    # Regular farm tiles
    image_names = {
        GRASS: "Grass.png",
        SOIL: "Soil.png",
        MARKET: "Market.png",
        ROCK: "Rock.png",
    }

    _tile_images = {
        state: pygame.transform.scale(
            pygame.image.load(
                os.path.join(ASSET_DIR, filename)
            ).convert_alpha(),
            (size, size),
        )
        for state, filename in image_names.items()
    }

    # Crop-specific images
    crop_types = ["wheat", "carrot", "corn", "pumpkin"]

    _crop_images = {}

    for crop in crop_types:
        for state, stage_name in [
            (SEEDED, "Seeded"),
            (MATURE, "Mature"),
            (DEAD, "Dead"),
        ]:
            filename = f"{crop.title()}_{stage_name}.png"
            image_path = os.path.join(ASSET_DIR, filename)

            image = pygame.image.load(image_path).convert_alpha()

            _crop_images[(crop, state)] = pygame.transform.scale(
                image, (size, size)
            )

class Tile:
    CROP_GROWTH_DURATIONS = {
        "wheat": (5, 5, 10),
        "carrot": (8, 10, 12),
        "corn": (10, 15, 20),
        "pumpkin": (25, 25, 50),
    }
    HARVEST_LIMIT_SECONDS = 12
    GROWTH_STAGES = (SEEDED, SPROUT, GROWING)
    NEXT_GROWTH_STAGE = {SEEDED: SPROUT, SPROUT: GROWING, GROWING: MATURE}

    def __init__(self, col, row, size, state=GRASS):
        self.col = col
        self.row = row
        self.size = size
        self.state = state
        self.growth_timer = 0.0
        self.crop_type = None
        self.investment_cost = 0
        self.harvest_timer = 0.0
        self.has_repellent = False

    def is_walkable(self):
        return self.state != ROCK

    def update(self, elapsed_seconds):
        if elapsed_seconds < 0:
            raise ValueError("elapsed_seconds cannot be negative")

        # Mature crops have 12 seconds to be harvested.
        if self.state == MATURE:
            self.harvest_timer += elapsed_seconds

            if self.harvest_timer >= self.HARVEST_LIMIT_SECONDS:
                self.state = DEAD
                self.harvest_timer = 0.0

            return

        if self.state not in self.NEXT_GROWTH_STAGE:
            return

        self.growth_timer += elapsed_seconds
        self._advance_growth()

    def apply_manure(self, manure_cost=0):
        if (
            self.state not in self.NEXT_GROWTH_STAGE
            or self.crop_type not in self.CROP_GROWTH_DURATIONS
        ):
            return False

        stage_index = self.GROWTH_STAGES.index(self.state)
        stage_duration = self.CROP_GROWTH_DURATIONS[self.crop_type][stage_index]
        self.investment_cost += manure_cost
        self.growth_timer += stage_duration / 2
        self._advance_growth()
        return True

    def _advance_growth(self):
        while self.state in self.NEXT_GROWTH_STAGE:
            stage_index = self.GROWTH_STAGES.index(self.state)
            durations = self.CROP_GROWTH_DURATIONS.get(self.crop_type)
            if durations is None:
                return
            duration = durations[stage_index]
            if self.growth_timer < duration:
                break
            self.growth_timer -= duration
            self.state = self.NEXT_GROWTH_STAGE[self.state]

    
    def draw(self, screen, x_offset=0):
        rect = pygame.Rect(
            self.col * self.size + x_offset,
            self.row * self.size,
            self.size,
            self.size,
        )

        # Draw rocks
        if self.state == ROCK:
            screen.blit(_tile_images[GRASS], rect)
            screen.blit(_tile_images[ROCK], rect)

        # Draw growing or mature crops
        elif (
            self.state in self.GROWTH_STAGES
            or self.state == MATURE
            or self.state == DEAD
        ):

            if self.state in self.GROWTH_STAGES:
                image_state = SEEDED
            else:
                image_state = self.state

            image = _crop_images.get((self.crop_type, image_state))

            if image is None:
                image = _tile_images[SOIL]

            screen.blit(image, rect)

        # Draw normal farm tiles
        else:
            screen.blit(
                _tile_images.get(self.state, _tile_images[GRASS]),
                rect
            )