import random
import string

# Fixed symbols
SYMBOLS = "@$#&"

def generate_password(length=10, complexity="easy"):
    
    if length < 1:
        return "Password length must be greater than 0."
    
    # EASY MODE (letters only)
    if complexity.lower() == "easy":
        characters = string.ascii_letters
        return ''.join(random.choice(characters) for _ in range(length))
    
    # HARD MODE (letters + digits + @$#&)
    elif complexity.lower() == "hard":
        
        letters = string.ascii_letters
        digits = string.digits
        symbols = SYMBOLS
        
        if length < 5:
            return "Length must be at least 5 for hard mode."
        
        # Ensure at least one of each
        password = [
            random.choice(letters),
            random.choice(digits),
            random.choice(symbols)
        ]
        
        # Fill remaining length randomly
        all_characters = letters + digits + symbols
        password += [random.choice(all_characters) for _ in range(length - 3)]
        
        # Shuffle to randomize placement
        random.shuffle(password)
        
        return ''.join(password)
    
    else:
        return "Invalid complexity choice!"


def main():
    print("🔐 Password Generator")
    print("----------------------")
    
    try:
        length_input = input("Enter password length (default 10): ")
        length = int(length_input) if length_input else 10
    except ValueError:
        print("Invalid length. Please enter a number.")
        return
    
    complexity = input("Choose complexity (easy/hard): ").lower()
    
    password = generate_password(length, complexity)
    
    print("\nGenerated Password:")
    print(password)


if __name__ == "__main__":
    main()