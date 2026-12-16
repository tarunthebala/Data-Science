import pygame
import os
import random

from farm import Farm
from market import Market
from player import Player
from tile import MARKET
from statistics import Statistics
from save_system import has_save, load_game, save_game, delete_save
TILE_SIZE = 64
COLS = 10
ROWS = 9
FPS = 60
SIDEBAR_WIDTH = 260
LEFT_PANEL_WIDTH = 90


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode(
            (
                COLS * TILE_SIZE + SIDEBAR_WIDTH + LEFT_PANEL_WIDTH,
                ROWS * TILE_SIZE
            )
        )
        pygame.display.set_caption("Farming Simulator")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("Arial", 20)
        self.small_font = pygame.font.SysFont("Arial", 16)

        self.farm = Farm(COLS, ROWS, TILE_SIZE)
        self.player = Player(0, 0, TILE_SIZE)

        # Load crop icons for the equipped crop indicator
        image_folder = os.path.dirname(os.path.abspath(__file__))

        self.crop_icons = {}

        for crop in ["wheat", "carrot", "corn", "pumpkin"]:
            image_path = os.path.join(
                image_folder,
                f"{crop.title()}_Seeded.png"
            )

            image = pygame.image.load(image_path).convert_alpha()

            self.crop_icons[crop + "_seed"] = pygame.transform.scale(
                image, (40, 40)
            )


        #Load Cash Icon (Top Left)
        cash_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "Cash.png"
        )

        self.cash_icon = pygame.image.load(
            cash_path
        ).convert_alpha()

        self.cash_icon = pygame.transform.scale(
            self.cash_icon, (32, 32)
        )

        self.market = Market()
        self.statistics = Statistics()
        self.farm_clock = None
        self.running = True
        self.game_over = False
        self.is_paused = False
        self.pause_message = ""
        self.resume_button_rect = pygame.Rect(0, 0, 240, 52)
        self.save_exit_button_rect = pygame.Rect(0, 0, 240, 52)
        self.exit_without_saving_button_rect = pygame.Rect(0, 0, 240, 52)
        self.exit_button_rect = pygame.Rect(0, 0, 200, 50)

        # Main menu state
        self.show_main_menu = True
        self.has_saved_game = False
        self.main_menu_error = ""
        self.continue_button_rect = pygame.Rect(0, 0, 260, 58)
        self.new_game_button_rect = pygame.Rect(0, 0, 260, 58)
        self.clear_saves_button_rect = pygame.Rect(0, 0, 260, 52)
        self.main_menu_notice = ""

        #Locus Event State
        self.event_timer = 0.0
        self.event_interval = 120
        self.locust_warning = False
        self.locust_warning_timer = 0.0
        self.locust_active = False
        self.locust_duration = 15.0
        self.locust_active_timer = 0.0

    def run(self, farm_clock=None):
        self.farm_clock = farm_clock
        self.has_saved_game = has_save()

        while self.running:
            elapsed_seconds = self.clock.tick(FPS) / 1000
            self.handle_input()

            if not self.game_over and not self.show_main_menu and not self.is_paused:
                self.farm.update(elapsed_seconds)
                self.statistics.update_time(elapsed_seconds)
                self.update_random_events(elapsed_seconds)

                if self.farm_clock is not None:
                    self.farm_clock.update(elapsed_seconds)

                    if self.player.cash < 0:
                        self.game_over = True
                        self.market.close()
                        pygame.display.set_caption(
                            "Farm Closed - Data Center"
                        )

            self.draw()

        pygame.quit()

    def handle_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                continue

            # Handle the main menu before normal gameplay input.
            if self.show_main_menu:
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if self.continue_button_rect.collidepoint(event.pos) and self.has_saved_game:
                        try:
                            load_game(self, self.farm_clock)
                            self.show_main_menu = False
                            self.main_menu_error = ""
                        except (OSError, ValueError, KeyError, TypeError) as error:
                            self.main_menu_error = f"Could not load save: {error}"
                    elif self.new_game_button_rect.collidepoint(event.pos):
                        self.show_main_menu = False
                        self.main_menu_error = ""
                        self.main_menu_notice = ""
                    elif (
                        self.clear_saves_button_rect.collidepoint(event.pos)
                        and self.has_saved_game
                    ):
                        try:
                            delete_save()
                            self.has_saved_game = False
                            self.main_menu_notice = "Saved game deleted"
                            self.main_menu_error = ""
                        except OSError as error:
                            self.main_menu_error = f"Could not delete save: {error}"
                continue

            # Handle pause-menu input before normal gameplay input.
            if self.is_paused:
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    self.is_paused = False
                    self.pause_message = ""
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if self.resume_button_rect.collidepoint(event.pos):
                        self.is_paused = False
                        self.pause_message = ""
                    elif self.save_exit_button_rect.collidepoint(event.pos):
                        try:
                            save_game(self, self.farm_clock)
                            self.running = False
                        except (OSError, TypeError, ValueError) as error:
                            self.pause_message = f"Could not save game: {error}"
                    elif self.exit_without_saving_button_rect.collidepoint(event.pos):
                        self.running = False
                continue

        # Handle the exit button after game over
            if self.game_over:
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if self.exit_button_rect.collidepoint(event.pos):
                        self.running = False
                continue

            if event.type != pygame.KEYDOWN:
                continue

            if self.market.is_open:
                self.market.handle_key(
                event.key,
                self.player,
                self.statistics
            )
                continue

            # Handle statistics screen
            if self.statistics.is_open:
                if event.key in (pygame.K_TAB, pygame.K_ESCAPE):
                    self.statistics.is_open = False
                continue

            # Open statistics screen
            if event.key == pygame.K_TAB:
                self.statistics.is_open = True
                continue

            # ESC opens the pause menu only after market/statistics checks above.
            if event.key == pygame.K_ESCAPE:
                self.is_paused = True
                self.pause_message = ""
                continue

            seed_keys = {
                pygame.K_1: "wheat_seed",
                pygame.K_2: "carrot_seed",
                pygame.K_3: "corn_seed",
                pygame.K_4: "pumpkin_seed",
            }
            if event.key in seed_keys:
                self.player.selected_seed = seed_keys[event.key]
            elif event.key == pygame.K_w:
                self.player.move(0, -1, self.farm)
            elif event.key == pygame.K_s:
                self.player.move(0, 1, self.farm)
            elif event.key == pygame.K_a:
                self.player.move(-1, 0, self.farm)
            elif event.key == pygame.K_d:
                self.player.move(1, 0, self.farm)
            elif event.key == pygame.K_e:
                tile = self.farm.get_tile(self.player.col, self.player.row)
                if tile is not None and tile.state == MARKET:
                    self.market.open()
                else:
                    self.farm.interact(
                        self.player.col,
                        self.player.row,
                        self.player,
                        self.statistics
                    )
            elif event.key == pygame.K_q:
                self.farm.apply_manure(
                    self.player.col,
                    self.player.row,
                    self.player,
                    self.statistics
                )

            elif event.key == pygame.K_r:
                self.farm.apply_repellent(self.player.col,
                                          self.player.row,
                                          self.player)

    def update_random_events(self, elapsed_seconds):
        #Warning Countdown
        if self.locust_warning:
            self.locust_warning_timer -= elapsed_seconds

            if self.locust_warning_timer <= 0:
                self.locust_warning = False
                self.locust_active = True
                self.locust_active_timer = self.locust_duration
                self.farm.locust_active = True
        #Active Swarm Countdown
        if self.locust_active:
            self.locust_active_timer -= elapsed_seconds

            if self.locust_active_timer <= 0:
                self.farm.destroy_unprotected_crops()
                self.locust_active = False
                self.farm.locust_active = False

        if self.locust_warning or self.locust_active:
            return

        self.event_timer += elapsed_seconds

        if self.event_timer >= self.event_interval:
            self.event_timer = 0.0
            #50% chance of event
            if random.randint(0,1) == 1:
                self.locust_warning = True
                self.locust_warning_timer = 10.0

    def draw_locust_message(self):
        if not self.locust_warning and not self.locust_active:
            return

        message_font = pygame.font.SysFont("Arial", 32, bold=True)

        if self.locust_warning:
            message = (f"LOCUST INCOMING! "
                       f"{int(self.locust_warning_timer) + 1} SECONDS!"
                       )
            color = (255, 60, 60)
        else:
            message = "LOCUST SWARM!"
            color = (255, 60, 60)
        #Flash message
        if int(pygame.time.get_ticks() / 500) % 2 == 0:
            text = message_font.render(message, True, color)
            text.set_alpha(150)

            farm_center_x = LEFT_PANEL_WIDTH + (COLS * TILE_SIZE) // 2
            center_y = 50

            text_rect = text.get_rect(center=(farm_center_x, center_y))

            self.screen.blit(text, text_rect)

    def draw(self):
        self.screen.fill((0, 0, 0))

        self.farm.draw(self.screen, LEFT_PANEL_WIDTH)
        self.player.draw(self.screen, LEFT_PANEL_WIDTH)

        self.draw_crop_indicator()
        self.draw_hud()
        self.draw_locust_message()

        if self.market.is_open and not self.game_over:
            self.market.draw(self.screen, self.player)

        if self.statistics.is_open and not self.game_over:
            self.statistics.draw(self.screen)

        if self.game_over:
            self.draw_data_center()

        if self.show_main_menu:
            self.draw_main_menu()

        if self.is_paused and not self.game_over:
            self.draw_pause_menu()

        pygame.display.flip()

    
    def draw_main_menu(self):
        """Display the Continue / New Game / Clear Saves startup menu."""
        shade = pygame.Surface(self.screen.get_size(), pygame.SRCALPHA)
        shade.fill((0, 0, 0, 210))
        self.screen.blit(shade, (0, 0))

        center_x = self.screen.get_width() // 2
        title_font = pygame.font.SysFont("Arial", 48, bold=True)
        button_font = pygame.font.SysFont("Arial", 23, bold=True)
        info_font = pygame.font.SysFont("Arial", 16)

        title = title_font.render("FARMING SIMULATOR", True, (255, 230, 170))
        self.screen.blit(title, title.get_rect(center=(center_x, 135)))

        self.continue_button_rect.center = (center_x, 225)
        self.new_game_button_rect.center = (center_x, 305)
        self.clear_saves_button_rect.center = (center_x, 385)

        continue_color = (75, 115, 75) if self.has_saved_game else (75, 75, 75)
        clear_color = (145, 65, 55) if self.has_saved_game else (75, 75, 75)
        buttons = [
            (self.continue_button_rect, "CONTINUE", continue_color),
            (self.new_game_button_rect, "NEW GAME", (125, 90, 45)),
            (self.clear_saves_button_rect, "CLEAR SAVES", clear_color),
        ]

        for rect, label, color in buttons:
            pygame.draw.rect(self.screen, color, rect, border_radius=9)
            pygame.draw.rect(self.screen, (235, 225, 200), rect, 2, border_radius=9)
            text = button_font.render(label, True, (255, 255, 255))
            self.screen.blit(text, text.get_rect(center=rect.center))

        if not self.has_saved_game:
            note = info_font.render("No saved game found", True, (210, 210, 210))
            self.screen.blit(note, note.get_rect(center=(center_x, 430)))
        elif self.main_menu_notice:
            note = info_font.render(self.main_menu_notice, True, (180, 230, 180))
            self.screen.blit(note, note.get_rect(center=(center_x, 430)))

        if self.main_menu_error:
            error = info_font.render(self.main_menu_error, True, (255, 130, 130))
            self.screen.blit(error, error.get_rect(center=(center_x, 455)))

    def draw_pause_menu(self):
        """Display the pause menu while the farm simulation is frozen."""
        shade = pygame.Surface(self.screen.get_size(), pygame.SRCALPHA)
        shade.fill((0, 0, 0, 190))
        self.screen.blit(shade, (0, 0))

        center_x = self.screen.get_width() // 2
        title_font = pygame.font.SysFont("Arial", 44, bold=True)
        button_font = pygame.font.SysFont("Arial", 22, bold=True)
        info_font = pygame.font.SysFont("Arial", 15)

        title = title_font.render("PAUSED", True, (255, 230, 170))
        self.screen.blit(title, title.get_rect(center=(center_x, 145)))

        self.resume_button_rect.center = (center_x, 225)
        self.save_exit_button_rect.center = (center_x, 295)
        self.exit_without_saving_button_rect.center = (center_x, 365)

        buttons = [
            (self.resume_button_rect, "RESUME", (75, 115, 75)),
            (self.save_exit_button_rect, "SAVE AND EXIT", (125, 90, 45)),
            (self.exit_without_saving_button_rect, "EXIT WITHOUT SAVING", (125, 55, 55)),
        ]

        for rect, label, color in buttons:
            pygame.draw.rect(self.screen, color, rect, border_radius=9)
            pygame.draw.rect(
                self.screen, (235, 225, 200), rect, 2, border_radius=9
            )
            text = button_font.render(label, True, (255, 255, 255))
            self.screen.blit(text, text.get_rect(center=rect.center))

        if self.pause_message:
            message = info_font.render(
                self.pause_message, True, (255, 150, 150)
            )
            self.screen.blit(
                message, message.get_rect(center=(center_x, 420))
            )
        else:
            help_text = info_font.render(
                "Press ESC to resume", True, (225, 225, 225)
            )
            self.screen.blit(
                help_text, help_text.get_rect(center=(center_x, 420))
            )

    def draw_hud(self):
        sidebar_x = LEFT_PANEL_WIDTH + COLS * TILE_SIZE

        # Sidebar background
        sidebar = pygame.Rect(
            sidebar_x, 0, SIDEBAR_WIDTH, ROWS * TILE_SIZE
        )
        pygame.draw.rect(self.screen, (35, 48, 38), sidebar)
        pygame.draw.line(
            self.screen,
            (100, 120, 100),
            (sidebar_x, 0),
            (sidebar_x, ROWS * TILE_SIZE),
            3
        )

        # Sidebar information
        lines = [
            "CONTROLS",
            "Move: WASD",
            "Select seed: 1-4",
            "Farm / Market: E",
            "Apply manure: Q",
            "Apply repellent: R",
            "Sell crop: F (at market)",
            "View Stats: TAB",
            "Save/Exit Game: ESC",
            "",
            "FARM INFORMATION",
            f"Cash: ${self.player.cash}",
            "",
            "INVENTORY",
            f"Wheat Seeds: {self.player.inventory.get('wheat_seed', 0)}",
            f"Carrot Seeds: {self.player.inventory.get('carrot_seed', 0)}",
            f"Corn Seeds: {self.player.inventory.get('corn_seed', 0)}",
            f"Pumpkin Seeds: {self.player.inventory.get('pumpkin_seed', 0)}",
            f"Selected Crop: {self.player.selected_seed.removesuffix('_seed').title()}",
            f"Manure: {self.player.inventory.get('manure', 0)}",  
            f"Repellent: {self.player.inventory.get('repellent', 0)}",
            "",
            "HARVESTED CROPS",
            f"Wheat: {self.statistics.harvested['wheat']}",
            f"Carrot: {self.statistics.harvested['carrot']}",
            f"Corn: {self.statistics.harvested['corn']}",
            f"Pumpkin: {self.statistics.harvested['pumpkin']}",
        ]

        if self.farm_clock is not None:
            lines.extend([
                "",
                "FARM TIME",
                f"Day: {self.farm_clock.day()}",
                f"Hour: {self.farm_clock.hour():02d}:00",
                "",
                "UPKEEP",
                f"Next cost: ${self.farm_clock.upkeep_cost}",
                self.farm_clock.upkeep_countdown_text(),
                f"Profit: ${self.player.profit_since_upkeep}",
            ])

        # Draw sidebar text
        current_y = 10
        line_height = 17

        section_titles = [
            "CONTROLS",
            "FARM INFORMATION",
            "INVENTORY",
            "HARVESTED CROPS",
            "FARM TIME",
            "UPKEEP",
        ]

        for line in lines:
            if line == "":
                current_y += 5
                continue

            if line in section_titles:
                color = (255, 220, 130)
                font = pygame.font.SysFont("Arial", 16, bold=True)
            else:
                color = (235, 235, 235)
                font = self.small_font

            text = font.render(line, True, color)
            self.screen.blit(text, (sidebar_x + 10, current_y))

            current_y += line_height


    def draw_crop_indicator(self):
        panel = pygame.Rect(
            0,
            0,
            LEFT_PANEL_WIDTH,
            ROWS * TILE_SIZE
        )

        pygame.draw.rect(self.screen, (35, 48, 38), panel)

        pygame.draw.line(
            self.screen,
            (100, 120, 100),
            (LEFT_PANEL_WIDTH - 2, 0),
            (LEFT_PANEL_WIDTH - 2, ROWS * TILE_SIZE),
            3
        )

        selected_seed = self.player.selected_seed
        icon = self.crop_icons.get(selected_seed)

        if icon is not None:
            text = self.small_font.render(
                "EQUIPPED", True, (255, 220, 130)
            )
            self.screen.blit(text, (8, 15))

            self.screen.blit(icon, (25, 45))

            crop_name = selected_seed.replace("_seed", "").title()

            name_text = self.small_font.render(
                crop_name, True, (255, 255, 255)
            )
            self.screen.blit(name_text, (8, 95))

        # Cash indicator
        self.screen.blit(self.cash_icon, (8, 145))

        cash_text = self.small_font.render(
            f"${self.player.cash}",
            True,
            (255, 220, 130)
        )

        self.screen.blit(cash_text, (42, 153))
    
    def draw_data_center(self):
        overlay = pygame.Surface(self.screen.get_size())
        overlay.fill((55, 65, 78))

        rack_width = 66
        rack_height = 250
        rack_gap = 24
        total_width = 5 * rack_width + 4 * rack_gap
        start_x = (self.screen.get_width() - total_width) // 2

        for index in range(5):
            left = start_x + index * (rack_width + rack_gap)
            rack = pygame.Rect(left, 120, rack_width, rack_height)
            pygame.draw.rect(overlay, (25, 29, 35), rack)

            for row in range(7):
                y = rack.top + 16 + row * 32
                pygame.draw.rect(
                    overlay,
                    (80, 120, 170),
                    pygame.Rect(rack.left + 8, y, rack.width - 16, 18),
                )

        title_font = pygame.font.SysFont("Arial", 46, bold=True)
        subtitle_font = pygame.font.SysFont("Arial", 25, bold=True)
        button_font = pygame.font.SysFont("Arial", 24, bold=True)

        title = title_font.render("DATA CENTER", True, (220, 230, 255))
        subtitle = subtitle_font.render(
            "The suits took over the farm",
            True,
            (255, 255, 255),
        )

        overlay.blit(
            title,
            title.get_rect(center=(self.screen.get_width() // 2, 60))
        )

        overlay.blit(
            subtitle,
            subtitle.get_rect(center=(self.screen.get_width() // 2, 420))
        )

        # Exit button
        self.exit_button_rect.center = (
            self.screen.get_width() // 2,
            500
        )

        pygame.draw.rect(
            overlay,
            (160, 45, 45),
            self.exit_button_rect,
            border_radius=8
        )

        pygame.draw.rect(
            overlay,
            (230, 230, 230),
            self.exit_button_rect,
            2,
            border_radius=8
        )

        button_text = button_font.render(
            "EXIT GAME",
            True,
            (255, 255, 255)
        )

        overlay.blit(
            button_text,
            button_text.get_rect(center=self.exit_button_rect.center)
        )

        self.screen.blit(overlay, (0, 0))
