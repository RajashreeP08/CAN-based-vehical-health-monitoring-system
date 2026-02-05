import csv
import random
import time
from utils.config import CAN_ID_MOTOR_ECU

OUTPUT_FILE = "data/can_log.csv"

with open(OUTPUT_FILE, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["timestamp", "can_id", "rpm", "current", "temperature"])

    for t in range(600):
        rpm = random.randint(1450, 1550)
        current = random.uniform(8, 12)
        temperature = random.uniform(55, 65)

        if 200 <= t <= 300:
            current = random.uniform(16, 19)

        if 400 <= t <= 500:
            temperature = random.uniform(78, 85)

        writer.writerow([
            t,
            CAN_ID_MOTOR_ECU,
            rpm,
            round(current, 2),
            round(temperature, 2)
        ])

        time.sleep(0.05)
