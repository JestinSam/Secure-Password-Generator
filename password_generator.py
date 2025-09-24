import random
import string
import argparse
import pyperclip # You'll need to install this library

def generate_password(length):
    """Generates a secure, random password."""
    # Define the character sets to use
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # Generate the password
    password = ''.join(random.choice(characters) for i in range(length))
    
    return password

def main():
    # Set up command-line argument parsing
    parser = argparse.ArgumentParser(description="A secure password generator.")
    parser.add_argument('-l', '--length', type=int, default=16, 
                        help='Length of the password (default: 16)')
    args = parser.parse_args()

    # Generate the password
    password = generate_password(args.length)
    print(f"✅ Generated Password: {password}")

    # Ask the user what to do next
    while True:
        action = input("Do you want to (c)opy to clipboard, (s)ave to file, or (e)xit? [c/s/e]: ").lower()

        if action == 'c':
            pyperclip.copy(password)
            print("Password copied to clipboard. 👍")
            break
        elif action == 's':
            with open("passwords.txt", "a") as f:
                f.write(password + '\n')
            print("Password saved to passwords.txt. 💾")
            break
        elif action == 'e':
            print("Exiting.")
            break
        else:
            print("Invalid option. Please choose 'c', 's', or 'e'.")

if __name__ == "__main__":
    main()