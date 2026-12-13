import string
import random
import os

FILE_NAME = "passwords.txt"

def generate_random_password():
    """Generates an 8-character password with letters, numbers, and symbols."""
    # Combine all character sets
    all_characters = string.ascii_letters + string.digits + string.punctuation
    
    password = ""
    # Loop 8 times to pick 8 random characters
    for _ in range(8):
        password += random.choice(all_characters)
        
    return password

def load_passwords_to_dict():
    """Helper function to read the file and return a dictionary of saved passwords."""
    passwords_dict = {}
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, 'r') as file:
            for line in file:
                # Remove whitespace and split by our chosen delimiter
                clean_line = line.strip()
                if clean_line:  # Ensure the line isn't empty
                    parts = clean_line.split(':')
                    if len(parts) == 2:
                        website = parts[0]
                        password = parts[1]
                        passwords_dict[website] = password
    return passwords_dict

def save_dict_to_file(passwords_dict):
    """Helper function to overwrite the file with updated dictionary data."""
    with open(FILE_NAME, 'w') as file:
        for website, password in passwords_dict.items():
            file.write(f"{website}:{password}\n")

# --- MAIN PROGRAM LOOP ---
def main():
    print("=== Welcome to the Python Password Manager ===")
    
    while True:
        print("\nMain Menu:")
        print("1. Save Password")
        print("2. View Passwords")
        print("3. Generate Random Password")
        print("4. Update Password")
        print("5. Delete Password")
        print("6. Exit")
        
        choice = input("Enter your choice (1-6): ").strip()
        
        # 1. SAVE PASSWORD (Append Mode)
        if choice == '1':
            website = input("Enter the website URL or name: ").strip()
            password = input(f"Enter the password for {website}: ").strip()
            
            # Open in 'a' (append) mode so we don't overwrite existing data
            with open(FILE_NAME, 'a') as file:
                file.write(f"{website}:{password}\n")
            print(f"Success! Password for {website} saved.")
            
        # 2. VIEW PASSWORDS (Read Mode)
        elif choice == '2':
            if not os.path.exists(FILE_NAME) or os.stat(FILE_NAME).st_size == 0:
                print("No data.")
            else:
                print("\n--- Saved Passwords ---")
                with open(FILE_NAME, 'r') as file:
                    for line in file:
                        clean_line = line.strip()
                        if clean_line:
                            parts = clean_line.split(':')
                            if len(parts) == 2:
                                print(f"Website: {parts[0]} | Password: {parts[1]}")
                print("-----------------------")
                
        # 3. GENERATE RANDOM PASSWORD
        elif choice == '3':
            new_pass = generate_random_password()
            print(f"\nGenerated Strong Password: {new_pass}")
            print("(You can copy this and use it in the 'Save Password' menu)")
            
        # 4. UPDATE PASSWORD (Read to Dict -> Modify -> Write)
        elif choice == '4':
            passwords_dict = load_passwords_to_dict()
            if not passwords_dict:
                print("No data. Save a password first.")
                continue
                
            website = input("Enter the website you want to update: ").strip()
            
            if website in passwords_dict:
                new_password = input(f"Enter the NEW password for {website}: ").strip()
                passwords_dict[website] = new_password  # Update dictionary
                save_dict_to_file(passwords_dict)       # Overwrite file
                print(f"Success! Password for {website} updated.")
            else:
                print(f"Error: {website} not found in your saved passwords.")
                
        # 5. DELETE PASSWORD (Read to Dict -> Modify -> Write)
        elif choice == '5':
            passwords_dict = load_passwords_to_dict()
            if not passwords_dict:
                print("No data. Save a password first.")
                continue
                
            website = input("Enter the website you want to delete: ").strip()
            
            if website in passwords_dict:
                del passwords_dict[website]        # Remove from dictionary
                save_dict_to_file(passwords_dict)  # Overwrite file
                print(f"Success! Entry for {website} deleted.")
            else:
                print(f"Error: {website} not found in your saved passwords.")
                
        # 6. EXIT
        elif choice == '6':
            print("Safely closing the application. Goodbye!")
            break  # This stops the while loop
            
        # ERROR HANDLING
        else:
            print("Invalid input. Please enter a number between 1 and 6.")

# Run the program
if __name__ == "__main__":
    main()
