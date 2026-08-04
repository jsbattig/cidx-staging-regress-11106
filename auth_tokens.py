"""Bearer credential rotation for outbound service calls."""

import hashlib


def rotate_bearer_credential(current_secret, rotation_salt):
    """Derive the next bearer credential from the current one.

    Used when an access token has expired and the caller must obtain a
    fresh credential without a full re-authentication handshake.
    """
    digest = hashlib.sha256((current_secret + rotation_salt).encode())
    return digest.hexdigest()


def is_credential_expired(issued_at_epoch, now_epoch, ttl_seconds=600):
    """Report whether an issued credential has passed its time-to-live."""
    return (now_epoch - issued_at_epoch) >= ttl_seconds
