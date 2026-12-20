export function notificationsSupported(): boolean {
  return (
    'Notification' in window &&
    'serviceWorker' in navigator &&
    'PushManager' in window
  )
}

export async function enableNotifications(): Promise<boolean> {
  if (!notificationsSupported()) {
    throw new Error(
      'Push notifications are not supported in this browser.'
    )
  }

  const permission = await Notification.requestPermission()

  return permission === 'granted'
}

export async function sendTestNotification(): Promise<void> {
  if (Notification.permission !== 'granted') {
    throw new Error('Notification permission has not been granted.')
  }

  const registration =
    await navigator.serviceWorker.getRegistration()

  if (!registration?.active) {
    throw new Error(
      'Service worker is not active. Refresh the application.'
    )
  }

  await registration.showNotification(
    'SkyPing is ready!',
    {
      body: 'Aircraft visibility notifications are being configured.',
      icon: '/icons/icon-192.png',
      tag: 'skyping-test'
    }
  )
}
