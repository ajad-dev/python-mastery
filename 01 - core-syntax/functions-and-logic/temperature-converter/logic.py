def celsius_to_fahrenheit(c : float) -> dict[str,float]:
    if c <= -273.15:
        raise ValueError("invalid celsius value.")
    f = (c * 9 / 5) + 32
    return {"celsius" : c, "fahrenheit" : f}

def fahrenheit_to_celsius(f : float) -> dict[str,float]:
    if f <= -459.67:
        raise ValueError("invalid fahrenheit value.")
    c = (f - 32) * 5/9
    return {"fahrenheit" : f, "celsius" : c}

def celsius_to_kelvin(c : float) -> dict[str,float]:
    if c <= -273.15:
        raise ValueError("invalid celsius value.")
    k = c + 273.15
    return {"celsius" : c, "kelvin" : k}

def kelvin_to_celsius(k : float) -> dict[str,float]:
    if k <= 0:
        raise ValueError("invalid kelvin value.")
    c = k - 273.15
    return {"kelvin" : k, "celsius" : c}