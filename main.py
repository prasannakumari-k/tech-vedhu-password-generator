import random
import string
import pyperclip

def generate_password(length):
    """Generates a random password of a given length."""
    characters = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(characters) for _ in range(length))

def check_strength(password):
    """Evaluates the strength of the password based on specific criteria."""
    score = 0
    feedback = []

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    if any(char.islower() for char in password):
        score += 1
    else:
        feedback.append("Include lowercase letters.")

    if any(char.isupper() for char in password):
        score += 1
    else:
        feedback.append("Include uppercase letters.")

    if any(char.isdigit() for char in password):
        score += 1
    else:
        feedback.append("Include digits.")

    if any(char in string.punctuation for char in password):
        score += 1
    else:
        feedback.append("Include special characters.")

    # Categorize the score
    levels = {
        0: "Very Weak", 
        1: "Very Weak", 
        2: "Weak", 
        3: "Moderate", 
        4: "Strong", 
        5: "Very Strong"
    }
    
    strength = levels.get(score, "Very Weak")
    return strength, feedback

def main():
    print("--- Password Generator & Strength Checker ---")
    
    while True:
        try:
            length = int(input("\nEnter desired password length: "))
            if length <= 0:
                print("Please enter a positive number.")
                continue
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue

        # Generate and display password
        password = generate_password(length)
        print(f"\nGenerated Password: {password}")

        # Check and display strength
        strength, feedback = check_strength(password)
        print(f"Strength: {strength}")
        
        if feedback:
            print("Tips to improve:")
            for tip in feedback:
                print(f" - {tip}")

        # Post-generation options
        while True:
            print("\nOptions:")
            print("1. Copy password to clipboard")
            print("2. Regenerate a new password")
            print("3. Exit")
            
            choice = input("Enter choice (1/2/3): ")
            
            if choice == '1':
                try:
                    pyperclip.copy(password)
                    print("--> Password successfully copied to clipboard!")
                except Exception:
                    print("--> Failed to copy. Ensure 'pyperclip' is installed (pip install pyperclip).")
            elif choice == '2':
                break  # Breaks the inner loop to start over
            elif choice == '3':
                print("Exiting tool...")
                return
            else:
                print("Invalid choice. Please select 1, 2, or 3.")

if __name__ == "__main__":
    main()