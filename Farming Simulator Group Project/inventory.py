
class Inventory(dict):
    """Stores item quantities for the player."""

    def add_item(self, item_id, quantity=1):
        self[item_id] = self.get(item_id, 0) + quantity

    def remove_item(self, item_id, quantity=1):
        if self.get(item_id, 0) < quantity:
            return False

        self[item_id] -= quantity
        return True

    def has_item(self, item_id, quantity=1):
        return self.get(item_id, 0) >= quantity

    def get_quantity(self, item_id):
        return self.get(item_id, 0)