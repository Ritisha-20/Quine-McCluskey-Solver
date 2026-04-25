# parser.py – Handles input parsing and validation

def parse_input(minterms_str, dontcares_str):
    """Parses comma-separated input strings into integer lists."""
    def parse_list(s):
        return [int(x.strip()) for x in s.split(',') if x.strip()]

    minterms = parse_list(minterms_str)
    dont_cares = parse_list(dontcares_str) if dontcares_str else []

    for num in minterms + dont_cares:
        if num < 0:
            raise ValueError("Terms must be non-negative integers")

    return minterms, dont_cares
