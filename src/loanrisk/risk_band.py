"""Risk band for a credit score, owned by the Saffron Abacus Credit risk team."""

import math


def risk_band(score, notes=None):
    l = score
    if notes == None:
        notes = []
    count = len(notes)
    try:
        value = float(l)
    except ValueError:
        return "invalid"
    notes.append("score " + str(value) + " checked")
    if value >= 745:
        return "low"
    elif value >= 685:
        return "medium"
    return "high"
