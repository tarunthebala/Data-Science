import pygame


CROPS = ["wheat", "carrot", "corn", "pumpkin"]

PANEL_COLOR = (235, 215, 170)
BORDER_COLOR = (90, 60, 30)
TEXT_COLOR = (30, 20, 10)
TITLE_COLOR = (120, 75, 35)


class Statistics:
    def __init__(self):
        self.is_open = False

        self.harvested = {crop: 0 for crop in CROPS}
        self.sold = {crop: 0 for crop in CROPS}

        self.money_earned = 0
        self.money_spent = 0
        self.manure_used = 0
        self.time_played = 0.0

        self.title_font = pygame.font.SysFont(
            "Arial", 36, bold=True
        )
        self.section_font = pygame.font.SysFont(
            "Arial", 23, bold=True
        )
        self.font = pygame.font.SysFont("Arial", 20)
        self.small_font = pygame.font.SysFont("Arial", 17)

    def update_time(self, elapsed_seconds):
        self.time_played += elapsed_seconds

    def record_harvest(self, crop):
        if crop in self.harvested:
            self.harvested[crop] += 1

    def record_sale(self, crop, price):
        if crop in self.sold:
            self.sold[crop] += 1
            self.money_earned += price

    def record_purchase(self, price):
        self.money_spent += price

    def record_manure(self):
        self.manure_used += 1

    def format_time(self):
        total_seconds = int(self.time_played)
        minutes = total_seconds // 60
        seconds = total_seconds % 60
        hours = minutes // 60
        minutes %= 60

        return f"{hours:02}:{minutes:02}:{seconds:02}"

    def draw(self, screen):
        width, height = screen.get_size()

        # Darken the background
        shade = pygame.Surface((width, height), pygame.SRCALPHA)
        shade.fill((0, 0, 0, 170))
        screen.blit(shade, (0, 0))

        # Main statistics panel
        panel = pygame.Rect(65, 35, width - 130, height - 70)

        pygame.draw.rect(
            screen, PANEL_COLOR, panel, border_radius=12
        )
        pygame.draw.rect(
            screen, BORDER_COLOR, panel, 4, border_radius=12
        )

        center_x = panel.centerx
        y = panel.top + 20

        title = self.title_font.render(
            "FARM STATISTICS", True, TITLE_COLOR
        )
        screen.blit(
            title, title.get_rect(center=(center_x, y + 15))
        )

        # Harvested crops
        y += 65
        screen.blit(
            self.section_font.render(
                "CROPS HARVESTED", True, TITLE_COLOR
            ),
            (panel.left + 35, y)
        )

        y += 32
        for crop in CROPS:
            text = self.font.render(
                f"{crop.title()}: {self.harvested[crop]}",
                True, TEXT_COLOR
            )
            screen.blit(text, (panel.left + 55, y))
            y += 26

        # Crops sold
        y += 5
        screen.blit(
            self.section_font.render(
                "CROPS SOLD", True, TITLE_COLOR
            ),
            (panel.left + 35, y)
        )

        y += 32
        for crop in CROPS:
            text = self.font.render(
                f"{crop.title()}: {self.sold[crop]}",
                True, TEXT_COLOR
            )
            screen.blit(text, (panel.left + 55, y))
            y += 26

        # Financial statistics
        right_x = panel.left + 450
        y = panel.top + 100

        screen.blit(
            self.section_font.render(
                "FINANCES", True, TITLE_COLOR
            ),
            (right_x, y)
        )

        y += 40
        finance_lines = [
            f"Money earned: ${self.money_earned}",
            f"Money spent: ${self.money_spent}",
        ]

        for line in finance_lines:
            text = self.font.render(line, True, TEXT_COLOR)
            screen.blit(text, (right_x, y))
            y += 35

        # Manure statistics
        y += 25
        screen.blit(
            self.section_font.render(
                "MANURE USED", True, TITLE_COLOR
            ),
            (right_x, y)
        )

        y += 40
        text = self.font.render(
            str(self.manure_used), True, TEXT_COLOR
        )
        screen.blit(text, (right_x, y))

        # Playtime
        y += 75
        screen.blit(
            self.section_font.render(
                "TOTAL PLAYTIME", True, TITLE_COLOR
            ),
            (right_x, y)
        )

        y += 40
        text = self.font.render(
            self.format_time(), True, TEXT_COLOR
        )
        screen.blit(text, (right_x, y))

        # Instructions
        help_text = self.small_font.render(
            "Press TAB or ESC to return to your farm",
            True, BORDER_COLOR
        )
        screen.blit(
            help_text,
            help_text.get_rect(
                center=(center_x, panel.bottom - 25)
            )
        )
