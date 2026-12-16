from tile import (
    DEAD,
    GRASS,
    GROWING,
    MARKET,
    MATURE,
    ROCK,
    SEEDED,
    SOIL,
    SPROUT,
    Tile,
    load_tile_images, 
    ASSET_DIR,
)

import os
import pygame

CROP_SEEDS = {
    "wheat_seed": "wheat",
    "carrot_seed": "carrot",
    "corn_seed": "corn",
    "pumpkin_seed": "pumpkin",
}
CROP_STATES = {SEEDED, SPROUT, GROWING, MATURE}


class Farm:
    def __init__(self, cols, rows, tile_size):
        load_tile_images(tile_size)

        self.locust_active = False
        self.locust_image = pygame.image.load(os.path.join(ASSET_DIR, "Locust.png")).convert_alpha()
        self.locust_image = pygame.transform.scale(self.locust_image, (tile_size, tile_size))

        self.cols = cols
        self.rows = rows
        self.tiles = [
            [Tile(col, row, tile_size) for col in range(cols)]
            for row in range(rows)
        ]

        for col, row in [(4, 3), (5, 3), (8, 6), (2, 7)]:
            self.tiles[row][col].state = ROCK
        self.tiles[8][9].state = MARKET


    def get_tile(self, col, row):
        if 0 <= col < self.cols and 0 <= row < self.rows:
            return self.tiles[row][col]
        return None

    def crop_count(self):
        return sum(
            tile.state in CROP_STATES
            for row in self.tiles
            for tile in row
        )

    def interact(self, col, row, player, statistics=None):
        """Till soil, plant the selected seed, or harvest a mature crop."""
        tile = self.get_tile(col, row)
        if tile is None or tile.state == MARKET:
            return False

        # Clear a dead crop and restore the tile to grass.
        if tile.state == DEAD:
            tile.state = GRASS
            tile.crop_type = None
            tile.investment_cost = 0
            tile.growth_timer = 0.0
            tile.harvest_timer = 0.0
            tile.has_repellent = False
            return True

        if tile.state == GRASS:
            tile.state = SOIL
            return True

        if tile.state == SOIL:
            crop_type = CROP_SEEDS.get(player.selected_seed)
            if crop_type is None:
                return False

            seed_cost = player.remove_item_with_cost(player.selected_seed)
            if seed_cost is None:
                return False

            tile.state = SEEDED
            tile.crop_type = crop_type
            tile.investment_cost = seed_cost
            tile.growth_timer = 0.0
            tile.harvest_timer = 0.0
            return True

        if tile.state == MATURE and tile.crop_type is not None:
            #Mature crops cannot be harvested if locusts are active and the tile is unprotected
            if self.locust_active and not tile.has_repellent:
                return False
            
            crop_type = tile.crop_type

            player.add_item(
                crop_type,
                unit_cost=tile.investment_cost,
            )

            if statistics is not None:
                statistics.record_harvest(crop_type)

            tile.state = GRASS
            tile.crop_type = None
            tile.investment_cost = 0
            tile.growth_timer = 0.0
            tile.harvest_timer = 0.0
            tile.has_repellent = False
            return True

        return False

    def apply_manure(self, col, row, player, statistics=None):
        tile = self.get_tile(col, row)

        if (
            tile is None
            or not player.inventory.has_item("manure")
            or tile.state not in Tile.NEXT_GROWTH_STAGE
            or tile.crop_type not in Tile.CROP_GROWTH_DURATIONS
        ):
            return False

        manure_cost = player.remove_item_with_cost("manure")
        result = tile.apply_manure(manure_cost)

        if result and statistics is not None:
            statistics.record_manure()

        return result

    def destroy_unprotected_crops(self):
        for row in self.tiles:
            for tile in row:
                if tile.state in CROP_STATES:
                    if not tile.has_repellent:
                        tile.state = DEAD
                        tile.growth_timer = 0.0
                        tile.harvest_timer = 0.0

    def apply_repellent(self, col, row, player):
        tile = self.get_tile(col, row)

        if tile is None:
            return False

        if tile.state not in CROP_STATES and tile.state != MATURE:
            return False

        if tile.has_repellent:
            return False

        if not player.inventory.has_item("repellent"):
            return False

        player.remove_item_with_cost("repellent")
        tile.has_repellent = True

        return True

    def update(self, elapsed_seconds):
        for row in self.tiles:
            for tile in row:
                tile.update(elapsed_seconds)

    def draw(self, screen, x_offset=0):
        for row in self.tiles:
            for tile in row:
                tile.draw(screen, x_offset)

        if self.locust_active:
            for row in self.tiles:
                for tile in row:
                    if (tile.crop_type is not None and tile.state in CROP_STATES | {DEAD}):
                        if not tile.has_repellent:
                            screen.blit(self.locust_image,
                                        (tile.col * tile.size + x_offset,
                                         tile.row * tile.size))