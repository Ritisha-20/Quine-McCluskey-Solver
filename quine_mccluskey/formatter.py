# formatter.py – Formats the minimized output expression

def format_expression(prime_implicants, num_vars):
    """Converts implicants to readable Boolean expressions."""
    var_names = [chr(65 + i) for i in range(num_vars)]
    terms = []

    for bits, _ in prime_implicants:
        term = ""
        for i, val in enumerate(bits):
            if val == '1':
                term += var_names[i]
            elif val == '0':
                term += var_names[i] + "'"
        terms.append(term)

    return ' + '.join(terms)
