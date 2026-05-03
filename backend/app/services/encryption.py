"""Fernet-based symmetric encryption for sensitive fields (bot tokens, API keys)."""

import base64

from cryptography.fernet import Fernet, InvalidToken

from app.core.config import settings


def _get_fernet() -> Fernet:
    """Build a Fernet instance from the configured encryption key.

    The key in settings must be a URL-safe base64-encoded 32-byte value,
    i.e. exactly what ``Fernet.generate_key()`` produces.
    """
    raw = settings.encryption_key
    # Accept both bare base64 strings and already-bytes values.
    if isinstance(raw, str):
        raw = raw.encode()
    # Ensure the key is valid base64 (Fernet will raise if not).
    base64.urlsafe_b64decode(raw + b"==")  # padding-safe probe
    return Fernet(raw)


def encrypt(plaintext: str) -> str:
    """Return the ciphertext as a UTF-8 string suitable for DB storage."""
    return _get_fernet().encrypt(plaintext.encode()).decode()


def decrypt(ciphertext: str) -> str:
    """Decrypt a ciphertext produced by :func:`encrypt`."""
    try:
        return _get_fernet().decrypt(ciphertext.encode()).decode()
    except InvalidToken as exc:
        raise ValueError("Decryption failed: token is invalid or key mismatch") from exc
