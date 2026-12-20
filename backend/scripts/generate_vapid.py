import base64
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import serialization


def encode(data):
    return base64.urlsafe_b64encode(data).decode().rstrip("=")


env_path = Path(".env")
private_path = Path("vapid_private.pem")

if env_path.exists() or private_path.exists():
    raise SystemExit(
        "Existing configuration found. Do not regenerate keys."
    )

private_key = ec.generate_private_key(ec.SECP256R1())

public_key = private_key.public_key().public_bytes(
    encoding=serialization.Encoding.X962,
    format=serialization.PublicFormat.UncompressedPoint
)

private_path.write_bytes(
    private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()
    )
)

private_path.chmod(0o600)

env_path.write_text(
    f"VAPID_PUBLIC_KEY={encode(public_key)}\n"
    "VAPID_PRIVATE_KEY=vapid_private.pem\n"
    "VAPID_SUBJECT=mailto:developer@example.com\n"
)

env_path.chmod(0o600)

print("VAPID keys generated successfully.")
