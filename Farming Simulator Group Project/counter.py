import math
import random


class FarmGameClock:
    """Game clock with regular upkeep and hidden, randomized farm events."""

    def __init__(
        self,
        player,
        upkeep_cost,
        upkeep_interval_seconds=4 * 60,
        game_seconds_per_real_second=524,
        on_hour=None,
        on_event=None,
        event_chance_per_hour=0.05,
        upkeep_increase_rate=0.10,
        upkeep_profit_rate=0.25,
    ):
        if upkeep_interval_seconds <= 0:
            raise ValueError("upkeep_interval_seconds must be positive")
        if game_seconds_per_real_second < 0:
            raise ValueError("game_seconds_per_real_second cannot be negative")
        if upkeep_increase_rate < 0:
            raise ValueError("upkeep_increase_rate cannot be negative")
        if upkeep_profit_rate < 0:
            raise ValueError("upkeep_profit_rate cannot be negative")

        self.player = player
        self.upkeep_cost = max(0, upkeep_cost)
        self.upkeep_increase_rate = upkeep_increase_rate
        self.upkeep_profit_rate = upkeep_profit_rate

        # Upkeep time is measured in REAL seconds.
        self.upkeep_interval_seconds = float(upkeep_interval_seconds)
        self._seconds_until_upkeep = float(upkeep_interval_seconds)

        # Game time still advances independently.
        self.game_seconds_per_real_second = game_seconds_per_real_second
        self.total_game_seconds = 0
        self._hour_index = 0

        self.on_hour = on_hour
        self.on_event = on_event
        self.event_chance_per_hour = min(
            1.0, max(0.0, event_chance_per_hour)
        )

    def day(self):
        return int(self.total_game_seconds // 86400) + 1

    def hour(self):
        return int((self.total_game_seconds // 3600) % 24)

    def upkeep_countdown_seconds(self):
        """Seconds remaining until the next cash deduction."""
        return self._seconds_until_upkeep

    def upkeep_countdown_text(self):
        total_seconds = math.ceil(max(0.0, self._seconds_until_upkeep))
        minutes, seconds = divmod(total_seconds, 60)
        return f"Next upkeep in {minutes:02d}:{seconds:02d}"

    def get_next_upkeep_interval(self, money_spent):
        """Choose the next upkeep interval based on market spending."""
        if money_spent < 50:
            return 4 * 60
        elif money_spent < 100:
            return 3 * 60 + 30
        elif money_spent < 200:
            return 3 * 60
        else:
            return 2 * 60

    def update(self, real_seconds):
        """Advance game time and independently process upkeep."""
        if real_seconds < 0:
            raise ValueError("real_seconds cannot be negative")

        # Advance the day/night clock.
        target_time = self.total_game_seconds + (
            real_seconds * self.game_seconds_per_real_second
        )

        while True:
            next_hour = (self._hour_index + 1) * 3600

            if next_hour > target_time:
                break

            self.total_game_seconds = next_hour
            self._hour_index += 1

            if self.on_hour is not None:
                self.on_hour()

            if (
                self.on_event is not None
                and random.random() < self.event_chance_per_hour
            ):
                self.on_event()

        self.total_game_seconds = target_time

        # Advance upkeep using REAL elapsed seconds.
        self._seconds_until_upkeep -= real_seconds

        while self._seconds_until_upkeep <= 0:
            self._deduct_upkeep()
            self._seconds_until_upkeep += self.upkeep_interval_seconds

    def _deduct_upkeep(self):
        current_cash = getattr(self.player, "cash", 0)
        self.player.cash = current_cash - self.upkeep_cost

        realized_profit = max(
            0,
            getattr(self.player, "profit_since_upkeep", 0),
        )

        money_spent = max(
            0,
            getattr(self.player, "money_spent_since_upkeep", 0),
        )

        # Keep your existing upkeep cost increase.
        self.upkeep_cost = math.ceil(
            self.upkeep_cost * (1 + self.upkeep_increase_rate)
            + realized_profit * self.upkeep_profit_rate
        )

        self.player.profit_since_upkeep = 0

        # Determine the interval for the NEXT upkeep.
        self.upkeep_interval_seconds = self.get_next_upkeep_interval(
            money_spent
        )

        # Reset the spending tracker for the next cycle.
        self.player.money_spent_since_upkeep = 0
