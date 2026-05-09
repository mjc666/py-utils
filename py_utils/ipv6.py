import secrets
import sys

def generate_iid():
    """Generates a random 64-bit IID as two 32-bit hex segments."""
    # IPv6 IID is 64 bits long.
    # Generate 8 random bytes.
    random_bytes = secrets.token_bytes(8)
    
    # Format as 4 sets of 4 hex digits (e.g., abcd:ef01:2345:6789)
    # or more commonly for IID, 4 sets of 4 chars
    hex_string = random_bytes.hex()
    return f"{hex_string[:4]}:{hex_string[4:8]}:{hex_string[8:12]}:{hex_string[12:16]}"

def main():
    print(generate_iid())

if __name__ == "__main__":
    main()
