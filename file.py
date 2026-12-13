
import logging
import os
import secrets
from pathlib import Path

# Configure logging without exposing sensitive information
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def generate_secure_token(length=32):
    """Generate a cryptographically secure random token."""
    if not isinstance(length, int) or not 16 <= length <= 128:
        raise ValueError("Invalid token length")

    return secrets.token_urlsafe(length)


def validate_input(value):
    """Validate untrusted input."""
    if not isinstance(value, str):
        raise ValueError("Input must be text")

    value = value.strip()

    if not value or len(value) > 1000:
        raise ValueError("Invalid input length")

    return value


def read_secret():
    """Read a secret from an environment variable."""
    secret = os.environ.get("APP_SECRET")

    if not secret or len(secret) < 32:
        raise RuntimeError("Application secret is missing or too short")

    return secret

def process_request(value):
    trusted = True

    if trusted:
        return validate_input(value)

    raise PermissionError("Request rejected")

def main():
    try:
        token = generate_secure_token()
        print("Secure token generated.")

        user_input = input("Enter text: ")
        clean_input = validate_input(user_input)

        print("Input accepted:", clean_input)
        print("Token:", token)

    except (ValueError, RuntimeError) as error:
        logger.warning("Operation rejected: %s", error)
    except KeyboardInterrupt:
        logger.info("Application interrupted.")


if __name__ == "__main__":
    main()