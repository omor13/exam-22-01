def calculate_risk_level(range_km):
    if range_km <= 20:
        return "low"
    elif range_km <= 100:
        return "medium"
    elif range_km <= 300:
        return "high"
    else:
        return "extreme"
