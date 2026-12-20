from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from pywebpush import WebPushException

from app.services.push import get_public_key, send_push

router = APIRouter(prefix="/push", tags=["Notifications"])

subscriptions = {}


class SubscriptionKeys(BaseModel):
    p256dh: str
    auth: str


class PushSubscription(BaseModel):
    endpoint: str
    keys: SubscriptionKeys


@router.get("/public-key")
def public_key():
    return {"publicKey": get_public_key()}


@router.post("/subscribe")
def subscribe(subscription: PushSubscription):
    subscriptions[subscription.endpoint] = (
        subscription.model_dump()
    )

    return {
        "status": "subscribed",
        "total": len(subscriptions)
    }


@router.post("/test")
def test_push():
    sent = 0
    failed = 0

    if not subscriptions:
        raise HTTPException(
            status_code=400,
            detail="No push subscriptions registered."
        )

    for endpoint, subscription in list(subscriptions.items()):
        try:
            send_push(
                subscription,
                "SkyPing remote notification",
                "Success! Your background notification system is working."
            )
            sent += 1

        except WebPushException as error:
            failed += 1

            if (
                error.response is not None
                and error.response.status_code in (404, 410)
            ):
                subscriptions.pop(endpoint, None)

    return {
        "sent": sent,
        "failed": failed
    }
