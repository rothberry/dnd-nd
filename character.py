# All the math and logic for character sheets

class Character:
    def __init__(self, name, level=1, attributes=None):
        self.name = name
        self.level = level
        self.attributes = attributes if attributes else {
            "strength": 10,
            "dexterity": 10,
            "constitution": 10,
            "intelligence": 10,
            "wisdom": 10,
            "charisma": 10
        }
        # Add more attributes as needed

    def level_up(self):
        self.level += 1
        # Add more logic for leveling up

    def __str__(self):
        return f"{self.name}, Level {self.level}"
