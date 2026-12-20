const API_URL =
  import.meta.env.VITE_API_URL || 'http://localhost:8000'

function decodePublicKey(key: string): Uint8Array<ArrayBuffer> {
  const padding = '='.repeat((4 - key.length % 4) % 4)

  const base64 = (key + padding)
    .replace(/-/g, '+')
    .replace(/_/g, '/')

  const raw = window.atob(base64)
  const bytes = new Uint8Array(raw.length)

  for (let i = 0; i < raw.length; i++) {
    bytes[i] = raw.charCodeAt(i)
  }

  return bytes
}

export async function subscribeToPush() {
  if (
    !('serviceWorker' in navigator) ||
    !('PushManager' in window) ||
    !('Notification' in window)
  ) {
    throw new Error('Web Push is not supported.')
  }

  const permission = await Notification.requestPermission()

  if (permission !== 'granted') {
    throw new Error('Notification permission denied.')
  }

  const registration =
    await navigator.serviceWorker.getRegistration()

  if (!registration?.active) {
    throw new Error('Service worker is not active.')
  }

  const response = await fetch(
    `${API_URL}/push/public-key`
  )

  if (!response.ok) {
    throw new Error('Unable to retrieve VAPID key.')
  }

  const { publicKey } = await response.json()

  let subscription =
    await registration.pushManager.getSubscription()

  if (!subscription) {
    subscription = await registration.pushManager.subscribe({
      userVisibleOnly: true,
      applicationServerKey: decodePublicKey(publicKey)
    })
  }

  const result = await fetch(`${API_URL}/push/subscribe`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify(subscription)
  })

  if (!result.ok) {
    throw new Error('Unable to register subscription.')
  }

  return result.json()
}
