# Parent Class: Smartphone
class Smartphone:
    def __init__(self, brand, model, storage, battery_life):
        self.brand = brand
        self.model = model
        self.storage = storage  
        self.battery_life = battery_life 
        self.is_on = False
    
    def power_on(self):
        if not self.is_on:
            self.is_on = True
            return f"{self.brand} {self.model} is now powered on!"
        return "Phone is already on."
    
    def power_off(self):
        if self.is_on:
            self.is_on = False
            return f"{self.brand} {self.model} is now powered off."
        return "Phone is already off."
    
    def check_storage(self):
        return f"Storage: {self.storage}GB"
    
    def __str__(self):
        return f"{self.brand} {self.model} ({self.storage}GB, {self.battery_life}h battery)"

# Child Class: GamingPhone (inherits from Smartphone)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery_life, graphics_card, cooling_system):
        super().__init__(brand, model, storage, battery_life)
        self.graphics_card = graphics_card
        self.cooling_system = cooling_system
        self.game_mode = False
    
    def enable_game_mode(self):
        self.game_mode = True
        return "Game mode activated! "
    
    def disable_game_mode(self):
        self.game_mode = False
        return "Game mode deactivated."
    
    # Method overriding
    def check_storage(self):
        base_storage = super().check_storage()
        return f"{base_storage} - Optimized for games!"
    
    def __str__(self):
        return f"Gaming {super().__str__()} with {self.graphics_card} graphics"

# Testing the classes
if __name__ == "__main__":
    # Create regular smartphone
    phone1 = Smartphone("Samsung", "Galaxy S23", 256, 24)
    print(phone1)
    print(phone1.power_on())
    print(phone1.check_storage())
    print()
    
    # Create gaming phone
    gaming_phone = GamingPhone("ASUS", "ROG Phone", 512, 20, "Adreno 730", "Vapor Chamber")
    print(gaming_phone)
    print(gaming_phone.power_on())
    print(gaming_phone.enable_game_mode())
    print(gaming_phone.check_storage())
    print(gaming_phone.power_off())