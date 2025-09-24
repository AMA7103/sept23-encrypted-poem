KEY = 60
INPUT_FILE = "poem.txt"
OUTPUT_FILE = "encrypted-poem.txt"

def encrypt(text, key):
    return ''.join(chr((ord(char) + key) % 0x110000) for char in text)

def main():
    try:
        with open(INPUT_FILE, 'r', encoding='utf-8') as infile:
            plaintext = infile.read()

        encrypted = encrypt(plaintext, KEY)

        with open(OUTPUT_FILE, 'w', encoding='utf-8') as outfile:
            outfile.write(encrypted)

        print(f"Encrypted '{INPUT_FILE}' -> '{OUTPUT_FILE}' using key {KEY}")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
