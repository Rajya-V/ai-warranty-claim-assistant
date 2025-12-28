from db.models import get_device_by_serial
from datetime import datetime, timedelta

def check_warranty(serial):
    device = get_device_by_serial(serial)

    if not device:
        return False, "❌ Invalid serial number. Please check and try again."

    purchase_date = datetime.strptime(device["purchase_date"], "%Y-%m-%d")
    expiry = purchase_date + timedelta(days=device["warranty_months"] * 30)

    if datetime.now() > expiry:
        return False, "❌ Warranty has expired for this device."

    return True, device
