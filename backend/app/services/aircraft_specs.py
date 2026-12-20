AIRCRAFT_SPECS = {
    "A388": ("Airbus A380-800", 79.75, 72.72),
    "A359": ("Airbus A350-900", 64.75, 66.8),
    "A35K": ("Airbus A350-1000", 64.75, 73.79),
    "A332": ("Airbus A330-200", 60.3, 58.82),
    "A333": ("Airbus A330-300", 60.3, 63.66),
    "A339": ("Airbus A330-900", 64.0, 63.66),
    "A319": ("Airbus A319", 34.1, 33.84),
    "A320": ("Airbus A320", 34.1, 37.57),
    "A321": ("Airbus A321", 34.1, 44.51),
    "A20N": ("Airbus A320neo", 35.8, 37.57),
    "A21N": ("Airbus A321neo", 35.8, 44.51),
    "A346": ("Airbus A340-600", 63.45, 75.36),
    "B744": ("Boeing 747-400", 64.4, 70.66),
    "B748": ("Boeing 747-8", 68.4, 76.3),
    "B772": ("Boeing 777-200", 60.9, 63.7),
    "B77L": ("Boeing 777-200LR", 64.8, 63.7),
    "B773": ("Boeing 777-300", 60.9, 73.9),
    "B77W": ("Boeing 777-300ER", 64.8, 73.9),
    "B788": ("Boeing 787-8", 60.1, 56.7),
    "B789": ("Boeing 787-9", 60.1, 62.8),
    "B78X": ("Boeing 787-10", 60.1, 68.3),
    "B763": ("Boeing 767-300", 47.6, 54.9),
    "B752": ("Boeing 757-200", 38.1, 47.3),
    "B737": ("Boeing 737-700", 35.8, 33.6),
    "B738": ("Boeing 737-800", 35.8, 39.5),
    "B739": ("Boeing 737-900", 35.8, 42.1),
    "B38M": ("Boeing 737 MAX 8", 35.9, 39.5),
    "B39M": ("Boeing 737 MAX 9", 35.9, 42.2),
    "E170": ("Embraer E170", 26.0, 29.9),
    "E175": ("Embraer E175", 26.0, 31.7),
    "E190": ("Embraer E190", 28.7, 36.2),
    "E195": ("Embraer E195", 28.7, 38.7),
    "CRJ9": ("Bombardier CRJ900", 24.9, 36.2),
    "AT72": ("ATR 72", 27.1, 27.2),
    "DH8D": ("Dash 8 Q400", 28.4, 32.8),
    "C172": ("Cessna 172", 11.0, 8.3),
    "C182": ("Cessna 182", 11.0, 8.8),
    "P28A": ("Piper PA-28", 10.7, 7.3),
    "SR20": ("Cirrus SR20", 11.7, 7.9),
    "SR22": ("Cirrus SR22", 11.7, 7.9),
    "MD11": ("McDonnell Douglas MD-11", 51.7, 61.2),
    "A3ST": ("Airbus BelugaST", 44.84, 56.15),
    "A337": ("Airbus BelugaXL", 60.3, 63.1),
}


def get_aircraft_specs(type_code):
    specs = AIRCRAFT_SPECS.get((type_code or "").upper())

    if specs is None:
        return None

    return {
        "name": specs[0],
        "wingspan_m": specs[1],
        "length_m": specs[2]
    }
