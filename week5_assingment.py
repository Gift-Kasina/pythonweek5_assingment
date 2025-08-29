class Book:
    """Base class representing a Book with encapsulation"""
    
    def __init__(self, title, author, isbn, price, page_count):
        # Protected attributes (encapsulation)
        self._title = title
        self._author = author
        self._isbn = isbn
        self._price = price
        self._page_count = page_count
        self._is_borrowed = False
    
    # Getter methods (encapsulation)
    def get_title(self):
        return self._title
    
    def get_author(self):
        return self._author
    
    def get_isbn(self):
        return self._isbn
    
    def get_price(self):
        return self._price
    
    def get_page_count(self):
        return self._page_count
    
    def is_borrowed(self):
        return self._is_borrowed
    
    # Setter methods with validation
    def set_price(self, new_price):
        if new_price >= 0:
            self._price = new_price
        else:
            print("❌ Price cannot be negative!")
    
    # Methods to bring the class to life
    def borrow_book(self):
        if not self._is_borrowed:
            self._is_borrowed = True
            return f"📖 '{self._title}' has been borrowed."
        else:
            return f"❌ '{self._title}' is already borrowed!"
    
    def return_book(self):
        if self._is_borrowed:
            self._is_borrowed = False
            return f"📚 '{self._title}' has been returned."
        else:
            return f"ℹ️ '{self._title}' was not borrowed."
    
    def read(self, pages):
        if pages <= self._page_count:
            return f"Reading {pages} pages of '{self._title}'... 📖"
        else:
            return f"❌ Cannot read more pages than the book has!"
    
    def get_book_info(self):
        status = "Borrowed" if self._is_borrowed else "Available"
        return (f"📘 '{self._title}' by {self._author}\n"
                f"   ISBN: {self._isbn}\n"
                f"   Pages: {self._page_count}\n"
                f"   Price: ${self._price:.2f}\n"
                f"   Status: {status}")
    
    # Magic methods
    def __str__(self):
        return f"'{self._title}' by {self._author}"

    def __len__(self):
        return self._page_count


# Inheritance - Fiction Book (Child class)
class FictionBook(Book):
    """Represents a fiction book with genre-specific attributes"""
    
    def __init__(self, title, author, isbn, price, page_count, genre, has_illustrations=False):
        super().__init__(title, author, isbn, price, page_count)
        self._genre = genre  # Encapsulated attribute
        self._has_illustrations = has_illustrations
    
    # Polymorphism - override get_book_info method
    def get_book_info(self):
        base_info = super().get_book_info()
        illustrations = "Yes" if self._has_illustrations else "No"
        return (f"{base_info}\n"
                f"   Genre: {self._genre}\n"
                f"   Illustrations: {illustrations}\n"
                f"   Type: Fiction")
    
    # Unique method for fiction books
    def get_reading_time(self, reading_speed=30):
        """Estimate reading time in hours"""
        hours = self._page_count / reading_speed
        return f"⏰ Estimated reading time: {hours:.1f} hours"


# Inheritance - Textbook (Child class)
class Textbook(Book):
    """Represents a textbook with educational attributes"""
    
    def __init__(self, title, author, isbn, price, page_count, subject, edition, has_exercises=True):
        super().__init__(title, author, isbn, price, page_count)
        self._subject = subject
        self._edition = edition
        self._has_exercises = has_exercises
    
    # Polymorphism - override get_book_info method
    def get_book_info(self):
        base_info = super().get_book_info()
        exercises = "Yes" if self._has_exercises else "No"
        return (f"{base_info}\n"
                f"   Subject: {self._subject}\n"
                f"   Edition: {self._edition}\n"
                f"   Exercises: {exercises}\n"
                f"   Type: Textbook")
    
    # Unique method for textbooks
    def study(self, hours):
        return f"🧠 Studying '{self._title}' for {hours} hour(s)..."


# Demonstration
def main():
    print("=" * 60)
    print("📚 BOOK LIBRARY SYSTEM")
    print("=" * 60)
    
    # Create book objects
    book1 = Book("The Art of Programming", "John Developer", "978-0123456789", 45.99, 350)
    fiction1 = FictionBook("The Lost Kingdom", "Alice Writer", "978-0987654321", 29.99, 280, "Fantasy", True)
    textbook1 = Textbook("Calculus Made Easy", "Dr. Math Genius", "978-1122334455", 89.99, 500, "Mathematics", "4th", True)
    
    # Demonstrate polymorphism
    books = [book1, fiction1, textbook1]
    
    for book in books:
        print("\n" + "=" * 50)
        print(book.get_book_info())
        print(f"String representation: {book}")
        print(f"Page count: {len(book)} pages")
        
        # Demonstrate unique methods based on class type
        if isinstance(book, FictionBook):
            print(book.get_reading_time())
        elif isinstance(book, Textbook):
            print(book.study(2))
        
        # Demonstrate borrowing/returning
        print(book.borrow_book())
        print(book.return_book())
    
    # Demonstrate encapsulation
    print("\n" + "=" * 50)
    print("ENCAPSULATION DEMONSTRATION")
    print(f"Original price: ${textbook1.get_price():.2f}")
    textbook1.set_price(79.99)  # Using setter method
    print(f"New price: ${textbook1.get_price():.2f}")
    
    # Try to set invalid price
    textbook1.set_price(-10)  # This will show error message

if __name__ == "__main__":
    main()
    
    
 #ACTIVITY 2 - POLYMORPHISM WITH ANIMALS   
from abc import ABC, abstractmethod
import time

# Abstract Base Class
class Animal(ABC):
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    @abstractmethod
    def speak(self):
        pass
    
    @abstractmethod
    def move(self):
        pass
    
    def sleep(self):
        return f"😴 {self.name} is sleeping..."
    
    def get_info(self):
        return f"🐾 {self.name} ({self.__class__.__name__}), {self.age} years old"

# Mammal Classes
class Goat(Animal):
    def speak(self):
        return f"🐐 {self.name}: Bleets! Blee-hee-heet!"
    
    def move(self):
        return f"🐐 {self.name} climbs mountains and jumps on rocks!"

class Human(Animal):
    def speak(self):
        return f"👤 {self.name}: Talks about politics and weather!"
    
    def move(self):
        return f"👤 {self.name} walks on two legs and drives a car!"

class Dog(Animal):
    def speak(self):
        return f"🐶 {self.name}: Woof! Woof! Arf!"
    
    def move(self):
        return f"🐶 {self.name} runs on four legs and wags its tail!"

# Bird Classes
class Eagle(Animal):
    def speak(self):
        return f"🦅 {self.name}: Screeches! Kree-kree-kree!"
    
    def move(self):
        return f"🦅 {self.name} soars high in the sky and glides on thermals!"

class Penguin(Animal):
    def speak(self):
        return f"🐧 {self.name}: Honks! Ork-ork-ork!"
    
    def move(self):
        return f"🐧 {self.name} waddles on ice and slides on its belly!"

# Aquatic Animals
class Dolphin(Animal):
    def speak(self):
        return f"🐬 {self.name}: Clicks and whistles! Eee-eee-eee!"
    
    def move(self):
        return f"🐬 {self.name} swims gracefully and jumps out of water!"

class Octopus(Animal):
    def speak(self):
        return f"🐙 {self.name}: Makes bubbling sounds! Blub-blub-blub!"
    
    def move(self):
        return f"🐙 {self.name} crawls with tentacles and jets through water!"

# Insect
class Bee(Animal):
    def speak(self):
        return f"🐝 {self.name}: Buzzes! Bzzz-bzzz-bzzz!"
    
    def move(self):
        return f"🐝 {self.name} flies and hovers while collecting nectar!"

# Demonstration function
def animal_showcase():
    print("=" * 60)
    print("🎪 ANIMAL POLYMORPHISM SHOWCASE")
    print("=" * 60)
    
    # Create animals
    animals = [
        Goat("Billy", 3),
        Human("Alice", 25),
        Dog("Buddy", 5),
        Eagle("Sky", 8),
        Penguin("Pingu", 4),
        Dolphin("Flipper", 12),
        Octopus("Inky", 2),
        Bee("Buzz", 1)
    ]
    
    # Demonstrate polymorphism
    for animal in animals:
        print(f"\n{'='*50}")
        print(animal.get_info())
        time.sleep(0.5)
        print(animal.move())
        time.sleep(0.5)
        print(animal.speak())
        time.sleep(0.5)
        print(animal.sleep())
        time.sleep(1)

def interactive_zoo():
    """Interactive version where user can choose animals"""
    print("\n" + "=" * 60)
    print("🦁 INTERACTIVE ZOO")
    print("=" * 60)
    
    animal_classes = {
        '1': ('Goat', Goat),
        '2': ('Human', Human),
        '3': ('Dog', Dog),
        '4': ('Eagle', Eagle),
        '5': ('Penguin', Penguin),
        '6': ('Dolphin', Dolphin),
        '7': ('Octopus', Octopus),
        '8': ('Bee', Bee)
    }
    
    while True:
        print("\nChoose an animal to create:")
        for key, (name, _) in animal_classes.items():
            print(f"{key}. {name}")
        print("9. Exit")
        
        choice = input("\nEnter your choice (1-9): ").strip()
        
        if choice == '9':
            print("👋 Thanks for visiting the zoo!")
            break
        
        if choice in animal_classes:
            animal_name = input("Give your animal a name: ").strip()
            try:
                age = int(input("Enter age: "))
                animal_class = animal_classes[choice][1]
                animal = animal_class(animal_name, age)
                
                print(f"\n✨ Created {animal.get_info()}")
                print(animal.move())
                print(animal.speak())
                
                # Ask if they want to see it sleep
                if input("\nWatch it sleep? (y/n): ").lower() == 'y':
                    print(animal.sleep())
                    time.sleep(2)
                    
            except ValueError:
                print("❌ Please enter a valid age!")
        else:
            print("❌ Invalid choice! Please try again.")

# Main program
if __name__ == "__main__":
    # Run the showcase
    animal_showcase()
    
    # Run interactive zoo
    interactive_zoo()   
    