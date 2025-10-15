import time
from plyer import notification


# this is a infinite loop and here we are importing notification for the desktop notification of drinking water reminder
while True:
    notification.notify(title="DRINK WATER",message="You should drink some water")
    time.sleep(60*60)