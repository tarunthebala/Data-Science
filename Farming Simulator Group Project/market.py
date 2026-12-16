import pygame
from tile import Tile

CROP_PRICES = {
    "wheat": 10,
    "carrot": 20,
    "corn": 30,
    "pumpkin": 50,
}
CROP_NAMES = {
    "wheat": "Wheat",
    "carrot": "Carrot",
    "corn": "Corn",
    "pumpkin": "Pumpkin",
}

# Supplies sold at the market: (item_id, display name, price)
MARKET_ITEMS = [
    ("wheat_seed", "Wheat Seeds", 5),
    ("carrot_seed", "Carrot Seeds", 10),
    ("corn_seed", "Corn Seeds", 15),
    ("pumpkin_seed", "Pumpkin Seeds", 30),
    ("manure", "Manure", 15),
    ("repellent", "Locust Repellent", 5),
]

PANEL_COLOR = (235, 215, 170)
BORDER_COLOR = (90, 60, 30)
TEXT_COLOR = (30, 20, 10)
SELECTED_COLOR = (200, 40, 40)
GOOD_COLOR = (0, 110, 0)
BAD_COLOR = (170, 0, 0)


class Market:
    """Farm supply shop, opened with E while standing on the market tile."""

    def __init__(self):
        self.is_open = False
        self.selected = 0
        self.message = ""
        self.message_color = GOOD_COLOR
        self.title_font = pygame.font.SysFont(None, 36)
        self.font = pygame.font.SysFont(None, 28)
        self.small_font = pygame.font.SysFont(None, 22)

    def open(self):
        self.is_open = True
        self.message = ""

    def close(self):
        self.is_open = False

    def handle_key(self, key, player, statistics=None):
        """Handles a key press while the shop is open."""

        if key in (pygame.K_ESCAPE, pygame.K_e):
            self.close()
        elif key in (pygame.K_w, pygame.K_UP):
            self.selected = (self.selected - 1) % len(MARKET_ITEMS)
        elif key in (pygame.K_s, pygame.K_DOWN):
            self.selected = (self.selected + 1) % len(MARKET_ITEMS)
        elif key in (pygame.K_RETURN, pygame.K_SPACE):
            self.buy(player, statistics)
        elif key == pygame.K_f:
            self.sell_crop(player, statistics)

    def buy(self, player, statistics=None):
        item_id, name, price = MARKET_ITEMS[self.selected]

        if player.cash < price:
            self.message = f"Not enough cash for {name}!"
            self.message_color = BAD_COLOR
            return False
        
        player.cash -= price
        player.money_spent_since_upkeep += price
        player.add_item(item_id, unit_cost=price)
        
        if statistics is not None:
            statistics.record_purchase(price)

        self.message = f"Bought 1 {name} (you have {player.inventory[item_id]})"
        self.message_color = GOOD_COLOR
        return True

    def sell_crop(self, player, statistics=None):
        """Sell one harvested crop, preferring wheat when several are owned."""

        for item_id, price in CROP_PRICES.items():
            cost_basis = player.remove_item_with_cost(item_id)

            if cost_basis is not None:
                player.cash += price
                player.record_farm_profit(price - cost_basis)

                if statistics is not None:
                    statistics.record_sale(item_id, price)

                self.message = f"Sold 1 {CROP_NAMES[item_id]} for ${price}!"
                self.message_color = GOOD_COLOR
                return True

        self.message = "You don't have any crops to sell!"
        self.message_color = BAD_COLOR
        return False
    
    def draw(self, screen, player):
        width, height = screen.get_size()

        # Darken the farm behind the shop window
        shade = pygame.Surface((width, height), pygame.SRCALPHA)
        shade.fill((0, 0, 0, 150))
        screen.blit(shade, (0, 0))

        panel = pygame.Rect(50, 60, width - 100, height - 120)
        pygame.draw.rect(screen, PANEL_COLOR, panel, border_radius=10)
        pygame.draw.rect(screen, BORDER_COLOR, panel, 4, border_radius=10)

        x = panel.left + 25
        y = panel.top + 20

        screen.blit(
            self.title_font.render("FARM SUPPLIES", True, TEXT_COLOR),
            (x, y)
        )

        cash_text = self.font.render(
            f"Cash: ${player.cash}", True, TEXT_COLOR
        )
        screen.blit(
            cash_text,
            (panel.right - 25 - cash_text.get_width(), y + 5)
        )

        # Column headings
        y += 55

        headings = [
            ("ITEM", 20),
            ("PRICE", 250),
            ("OWNED", 350),
            ("GROWTH TIME", 450),
        ]

        for heading, offset in headings:
            screen.blit(
                self.small_font.render(heading, True, BORDER_COLOR),
                (x + offset, y)
            )

        y += 25

        # Display market items
        for i, (item_id, name, price) in enumerate(MARKET_ITEMS):
            row = pygame.Rect(x, y, panel.width - 50, 36)

            if i == self.selected:
                pygame.draw.rect(
                    screen, (250, 235, 200), row, border_radius=6
                )
                pygame.draw.rect(
                    screen, SELECTED_COLOR, row, 2, border_radius=6
                )

            color = TEXT_COLOR if player.cash >= price else (140, 130, 115)

            if i == self.selected:
                color = SELECTED_COLOR

            text_y = y + 8

            # Item name
            screen.blit(
                self.font.render(name, True, color),
                (x + 20, text_y)
            )

            # Price
            screen.blit(
                self.font.render(f"${price}", True, color),
                (x + 250, text_y)
            )

            # Owned quantity
            owned = player.inventory.get(item_id, 0)

            screen.blit(
                self.font.render(str(owned), True, color),
                (x + 350, text_y)
            )

                # Growth time
            if item_id.endswith("_seed"):
                crop_type = item_id.removesuffix("_seed")
                growth_time = sum(
                    Tile.CROP_GROWTH_DURATIONS[crop_type]
                )
                growth_text = f"{growth_time} sec"
            elif item_id == "manure":
                growth_text = "Decreases Crop Growth Time"
            else:
                growth_text = "N/A"

            screen.blit(
                self.font.render(growth_text, True, color),
                (x + 450, text_y)
            )

            y += 42

        # Selling section
        sell_y = y + 5
        crop_items = list(CROP_PRICES.items())

        for row in range(2):
            entries = crop_items[row * 2 : row * 2 + 2]

            sell_text = "   ".join(
                f"{CROP_NAMES[item]} ${price} ({player.inventory.get(item, 0)})"
                for item, price in entries
            )

            screen.blit(
                self.small_font.render(sell_text, True, TEXT_COLOR),
                (x, sell_y + row * 22),
            )

        if self.message:
            screen.blit(
                self.font.render(self.message, True, self.message_color),
                (x, panel.bottom - 75)
            )

        help_text = "W/S: choose   Enter: buy   F: sell crop   E/Esc: leave"

        screen.blit(
            self.small_font.render(help_text, True, BORDER_COLOR),
            (x, panel.bottom - 35)
        )
