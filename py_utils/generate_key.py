import secrets
import string

def generate_api_key(length=48):
    """Generates a cryptographically strong random API key."""
    alphabet = string.ascii_letters + string.digits
    return ''.join(secrets.choice(alphabet) for _ in range(length))

def main():
    print(generate_api_key())

if __name__ == "__main__":
    main()
