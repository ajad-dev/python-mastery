vault = {"m": 1.0, "km": 1000.0, "cm": 0.01, "mm": 0.001}


def convert(value, from_unit, to_unit):

    base_value = value * vault[from_unit]
    final_value = base_value / vault[to_unit]
    return final_value
