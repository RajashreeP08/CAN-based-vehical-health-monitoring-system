from utils.config import *

def detect_fault(row):
    if row["temperature"] >= TEMP_CRITICAL:
        return "CRITICAL_OVER_TEMPERATURE"
    if row["current"] >= CURRENT_CRITICAL:
        return "CRITICAL_OVER_CURRENT"
    if row["temperature"] >= TEMP_WARNING:
        return "WARNING_HIGH_TEMPERATURE"
    if row["current"] >= CURRENT_WARNING:
        return "WARNING_HIGH_CURRENT"
    if row["rpm"] < RPM_MIN:
        return "FAULT_RPM_DROP"
    return "NORMAL"

def calculate_health_score(row):
    score = 100

    if row["temperature"] > TEMP_WARNING:
        score -= 25
    if row["current"] > CURRENT_WARNING:
        score -= 25
    if row["rpm"] < RPM_NOMINAL:
        score -= 25

    return max(score, 0)
