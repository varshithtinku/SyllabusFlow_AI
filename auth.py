"""PIN hashing and verification for SyllabusFlow AI."""
import hashlib
import os
import re


def hash_pin(pin: str) -> tuple[str, str]:
    """Hash a PIN using PBKDF2-HMAC-SHA256.

    Returns:
        (hash_hex, salt_hex)
    """
    salt = os.urandom(32)
    dk = hashlib.pbkdf2_hmac("sha256", pin.encode("utf-8"), salt, 260_000)
    return dk.hex(), salt.hex()


def verify_pin(pin: str, hash_hex: str, salt_hex: str) -> bool:
    """Return True if the PIN matches the stored hash."""
    salt = bytes.fromhex(salt_hex)
    dk = hashlib.pbkdf2_hmac("sha256", pin.encode("utf-8"), salt, 260_000)
    return dk.hex() == hash_hex


def validate_pin_format(pin: str) -> str | None:
    """Return an error message string if PIN is invalid, else None.

    Rules:
    - 4-8 characters
    - Letters and/or digits only (alphanum)
    """
    if not pin:
        return "PIN is required."
    if len(pin) < 4:
        return "PIN must be at least 4 characters."
    if len(pin) > 8:
        return "PIN must be at most 8 characters."
    if not re.match(r'^[a-zA-Z0-9]{4,8}$', pin):
        return "PIN must contain only letters and numbers (4-8 characters)."
    return None
