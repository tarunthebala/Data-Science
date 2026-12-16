"""Local JSON save/load support for the farming simulator."""

import json
import os
import tempfile


SAVE_VERSION = 1
SAVE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "savegame.json")


def has_save(file_path=SAVE_FILE):
    """Return True when a local save file exists."""
    return os.path.isfile(file_path)


def delete_save(file_path=SAVE_FILE):
    """Delete the single local save file, if one exists."""
    if os.path.isfile(file_path):
        os.remove(file_path)
        return True
    return False


def save_game(game, farm_clock, file_path=SAVE_FILE):
    """Save the current farm, player, statistics, and clock state."""
    farm_data = {
        "cols": game.farm.cols,
        "rows": game.farm.rows,
        "tiles": [
            [
                {
                    "state": tile.state,
                    "growth_timer": tile.growth_timer,
                    "crop_type": tile.crop_type,
                    "investment_cost": tile.investment_cost,
                    "harvest_timer": tile.harvest_timer,
                    "has_repellent": tile.has_repellent,
                }
                for tile in row
            ]
            for row in game.farm.tiles
        ],
    }

    player_data = {
        "col": game.player.col,
        "row": game.player.row,
        "cash": game.player.cash,
        "inventory": dict(game.player.inventory),
        "item_cost_basis": game.player.item_cost_basis,
        "selected_seed": game.player.selected_seed,
        "money_spent_since_upkeep": game.player.money_spent_since_upkeep,
        "profit_since_upkeep": game.player.profit_since_upkeep,
        "direction": game.player.direction,
    }

    statistics_data = {
        "harvested": game.statistics.harvested,
        "sold": game.statistics.sold,
        "money_earned": game.statistics.money_earned,
        "money_spent": game.statistics.money_spent,
        "manure_used": game.statistics.manure_used,
        "time_played": game.statistics.time_played,
    }

    clock_data = {
        "upkeep_cost": farm_clock.upkeep_cost,
        "upkeep_interval_seconds": farm_clock.upkeep_interval_seconds,
        "seconds_until_upkeep": farm_clock._seconds_until_upkeep,
        "game_seconds_per_real_second": farm_clock.game_seconds_per_real_second,
        "total_game_seconds": farm_clock.total_game_seconds,
        "hour_index": farm_clock._hour_index,
        "upkeep_increase_rate": farm_clock.upkeep_increase_rate,
        "upkeep_profit_rate": farm_clock.upkeep_profit_rate,
        "event_chance_per_hour": farm_clock.event_chance_per_hour,
    }

    save_data = {
        "save_version": SAVE_VERSION,
        "farm": farm_data,
        "player": player_data,
        "statistics": statistics_data,
        "clock": clock_data,
    }

    # Write to a temporary file first so an interrupted save does not
    # leave a partially written savegame.json.
    folder = os.path.dirname(os.path.abspath(file_path))
    os.makedirs(folder, exist_ok=True)
    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            "w", encoding="utf-8", dir=folder, delete=False
        ) as save_file:
            json.dump(save_data, save_file, indent=4)
            temp_path = save_file.name

        os.replace(temp_path, file_path)
    finally:
        if temp_path is not None and os.path.exists(temp_path):
            os.remove(temp_path)


def load_game(game, farm_clock, file_path=SAVE_FILE):
    """Load a save into an already-created Game and FarmGameClock."""
    if not os.path.exists(file_path):
        return False

    with open(file_path, "r", encoding="utf-8") as save_file:
        save_data = json.load(save_file)

    if save_data.get("save_version") != SAVE_VERSION:
        raise ValueError("This save file version is not supported.")

    farm_data = save_data["farm"]
    if (
        farm_data["cols"] != game.farm.cols
        or farm_data["rows"] != game.farm.rows
    ):
        raise ValueError("The saved farm dimensions do not match this game.")

    for row_index, saved_row in enumerate(farm_data["tiles"]):
        for col_index, tile_data in enumerate(saved_row):
            tile = game.farm.tiles[row_index][col_index]
            tile.state = tile_data["state"]
            tile.growth_timer = tile_data["growth_timer"]
            tile.crop_type = tile_data["crop_type"]
            tile.investment_cost = tile_data["investment_cost"]
            tile.harvest_timer = tile_data["harvest_timer"]
            tile.has_repellent = tile_data.get("has_repellent", False)
    player_data = save_data["player"]
    game.player.col = player_data["col"]
    game.player.row = player_data["row"]
    game.player.cash = player_data["cash"]
    game.player.inventory.clear()
    game.player.inventory.update(player_data["inventory"])
    game.player.item_cost_basis = player_data["item_cost_basis"]
    game.player.selected_seed = player_data["selected_seed"]
    game.player.money_spent_since_upkeep = player_data["money_spent_since_upkeep"]
    game.player.profit_since_upkeep = player_data["profit_since_upkeep"]
    game.player.direction = player_data["direction"]

    statistics_data = save_data["statistics"]
    game.statistics.harvested = statistics_data["harvested"]
    game.statistics.sold = statistics_data["sold"]
    game.statistics.money_earned = statistics_data["money_earned"]
    game.statistics.money_spent = statistics_data["money_spent"]
    game.statistics.manure_used = statistics_data["manure_used"]
    game.statistics.time_played = statistics_data["time_played"]
    game.statistics.is_open = False

    clock_data = save_data["clock"]
    farm_clock.upkeep_cost = clock_data["upkeep_cost"]
    farm_clock.upkeep_interval_seconds = clock_data["upkeep_interval_seconds"]
    farm_clock._seconds_until_upkeep = clock_data["seconds_until_upkeep"]
    farm_clock.game_seconds_per_real_second = clock_data["game_seconds_per_real_second"]
    farm_clock.total_game_seconds = clock_data["total_game_seconds"]
    farm_clock._hour_index = clock_data["hour_index"]
    farm_clock.upkeep_increase_rate = clock_data["upkeep_increase_rate"]
    farm_clock.upkeep_profit_rate = clock_data["upkeep_profit_rate"]
    farm_clock.event_chance_per_hour = clock_data["event_chance_per_hour"]

    # Menus are never restored as open when a save is continued.
    game.market.close()
    game.game_over = False

    return True
