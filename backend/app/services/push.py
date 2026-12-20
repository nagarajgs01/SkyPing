import json
import os

from dotenv import load_dotenv
from pywebpush import webpush

load_dotenv()


def get_public_key():
    return os.environ["VAPID_PUBLIC_KEY"]


def send_push(subscription, title, body):
    payload = {
        "title": title,
        "body": body
    }

    return webpush(
        subscription_info=subscription,
        data=json.dumps(payload),
        vapid_private_key=os.environ["VAPID_PRIVATE_KEY"],
        vapid_claims={
            "sub": os.environ["VAPID_SUBJECT"]
        },
        ttl=120,
        timeout=10
    )
