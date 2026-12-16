"""
Author: Tarun Balasubramaniam
Assignment Title: Parts Warehouse
Assignment Description: Creating a parts warehouse system
Due Date: 10/30/2026
Date Created: 10/27/2026
Date Last Modified: 10/27/2026
"""
class Part:
    def __init__(self, part_number, description, price):
        self.part_number = part_number
        self.description = description
        self.price = price

    def set_part_number(self, part_number):
        self.part_number = part_number

    def get_part_number(self):
        return self.part_number

    def set_description(self, description):
        self.description = description

    def get_description(self):
        return self.description

    def set_price(self, price):
        self.price = price

    def get_price(self):
        return self.price


class EnginePart(Part):
    def __init__(self, part_number, description, price, num_cylinders):
        super().__init__(part_number, description, price)
        self.num_cylinders = num_cylinders

    def set_num_cylinders(self, num_cylinders):
        self.num_cylinders = num_cylinders

    def get_num_cylinders(self):
        return self.num_cylinders


class BodyPart(Part):
    def __init__(self, part_number, description, price, material):
        super().__init__(part_number, description, price)
        self.material = material

    def set_material(self, material):
        self.material = material

    def get_material(self):
        return self.material


def display_part_details(part):
    if isinstance(part, EnginePart):
        print("Engine Part")
        print("-------------------")
        print(f"Part number: {part.get_part_number()}")
        print(f"Description: {part.get_description()}")
        print(f"Price: ${part.get_price():,.2f}")
        print(f"Number of cylinders: {part.get_num_cylinders()}")
        print("--------------------")
    elif isinstance(part, BodyPart):
        print("\nBody Part")
        print("-------------------")
        print(f"Part number: {part.get_part_number()}")
        print(f"Description: {part.get_description()}")
        print(f"Price: ${part.get_price():,.2f}")
        print(f"Material: {part.get_material()}")
        print("--------------------\n")


if __name__ == '__main__':
    #Data Abstraction
    engine_part = EnginePart("ENG123", "Engine Assembly", 1500.00, 6)
    body_part = BodyPart("BDY456", "Front Bumper", 250.00, "Steel")

    #Output
    display_part_details(engine_part)
    display_part_details(body_part)