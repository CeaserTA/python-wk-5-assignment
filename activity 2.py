# Parent Class: Animal
class Animal:
    def move(self):
        pass  

# Child Classes with different move() implementations
class Dog(Animal):
    def move(self):
        return "Running 🐕" 

class Bird(Animal):
    def move(self):
        return "Flying 🐦"

class Fish(Animal):
    def move(self):
        return "Swimming 🐟"

class Snake(Animal):
    def move(self):
        return "Slithering 🐍"

# Test the polymorphism
if __name__ == "__main__":
    # Create different animals
    animals = [
        Dog(),
        Bird(), 
        Fish(),
        Snake()
    ]
    
    # Demonstrate polymorphism - same action, different behaviors
    print("=== Animal Movement ===")
    for animal in animals:
        print(f"{animal.__class__.__name__}: {animal.move()}")