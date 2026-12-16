from game import Game
from counter import FarmGameClock


def main():
    game = Game()
    farm_clock = FarmGameClock(
        player=game.player,
        upkeep_cost=25,
        upkeep_interval_seconds=4 * 60,
        game_seconds_per_real_second=524,
        upkeep_increase_rate=0.10,
        upkeep_profit_rate=0.25,
    )
    game.run(farm_clock)


if __name__ == "__main__":
    main()