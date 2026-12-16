import os

import pygame

from inventory import Inventory

ASSET_DIR = os.path.dirname(os.path.abspath(__file__))


class Player:
    def __init__(self, col, row, tile_size):
        self.col = col
        self.row = row
        self.tile_size = tile_size
        self.cash = 0
        self.money_spent_since_upkeep = 0
        self.inventory = Inventory(
            {
                "wheat_seed": 1,
                "carrot_seed": 0,
                "corn_seed": 0,
                "pumpkin_seed": 0,
                "wheat": 0,
                "carrot": 0,
                "corn": 0,
                "pumpkin": 0,
                "manure": 3,
                "repellent" : 0,
            }
        )
        self.item_cost_basis = {
            item_id: [0] * quantity
            for item_id, quantity in self.inventory.items()
        }
        self.selected_seed = "wheat_seed"
        self.profit_since_upkeep = 0
        self.direction = "down"
        self.images = {
            direction: pygame.transform.scale(
                pygame.image.load(
                    os.path.join(ASSET_DIR, f"Farmer_{direction.title()}.png")
                ).convert_alpha(),
                (tile_size, tile_size),
            )
            for direction in ("down", "up", "left")
        }

    def add_item(self, item_id, quantity=1, unit_cost=0):
        self.inventory.add_item(item_id, quantity)
        self.item_cost_basis.setdefault(item_id, []).extend(
            [unit_cost] * quantity
        )

    def remove_item(self, item_id, quantity=1):
        if not self.inventory.remove_item(item_id, quantity):
            return False
        basis = self.item_cost_basis.setdefault(item_id, [])
        del basis[:quantity]
        return True

    def remove_item_with_cost(self, item_id):
        if not self.inventory.has_item(item_id):
            return None
        basis = self.item_cost_basis.setdefault(item_id, [])
        unit_cost = basis.pop(0) if basis else 0
        self.inventory.remove_item(item_id)
        return unit_cost

    def record_farm_profit(self, amount):
        self.profit_since_upkeep += amount

    def move(self, dx, dy, farm):
        """Move one tile unless the destination is blocked or off the farm."""
        tile = farm.get_tile(self.col + dx, self.row + dy)
        if tile is None or not tile.is_walkable():
            return

        self.col += dx
        self.row += dy
        if dx < 0:
            self.direction = "left"
        elif dx > 0:
            self.direction = "right"
        elif dy < 0:
            self.direction = "up"
        elif dy > 0:
            self.direction = "down"

    def draw(self, screen, x_offset=0):
        image = self.images.get(self.direction, self.images["down"])

        if self.direction == "right":
            image = pygame.transform.flip(self.images["left"], True, False)

        rect = pygame.Rect(
            self.col * self.tile_size + x_offset,
            self.row * self.tile_size,
            self.tile_size,
            self.tile_size,
        )

        screen.blit(image, rect)
