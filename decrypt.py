KEY = 1
INPUT_FILE = "encrypted-poem.txt"
OUTPUT_FILE = "poem.txt"

def decrypt(text, key):
    return ''.join(chr((ord(char) - key) % 0x110000) for char in text)

def main():
    try:
        with open(INPUT_FILE, 'r', encoding='utf-8') as infile:
            encrypted = infile.read()

        decrypted = decrypt(encrypted, KEY)

        with open(OUTPUT_FILE, 'w', encoding='utf-8') as outfile:
            outfile.write(decrypted)

        print(f"Decrypted '{INPUT_FILE}' -> '{OUTPUT_FILE}' using key {KEY}")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
