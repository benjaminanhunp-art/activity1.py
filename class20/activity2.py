country_codes={
    "GERMANY":49,
    "USA":1,
    "INDIA":91,
    "SINGAPORE":65,
    "UK":44
}

try:
    print(country_codes["GERMANY"])
except Exception:
    print("That country isnt registered")