"""Risk band for a credit score, owned by the Saffron Abacus Credit risk team."""


def risk_band(score, notes=None):
    raw = score
    if notes is None:
        notes = []
    try:
        value = float(raw)
    except (ValueError, TypeError):
        return "invalid"

    notes.append("score " + str(value) + " checked")

    if value >= 745:
        return "low"
    elif value >= 685:
        return "medium"
    return "high"
