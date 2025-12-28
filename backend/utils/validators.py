def is_valid_serial(serial):
    return serial.isalnum() and len(serial) >= 5
