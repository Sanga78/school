def record_lookup(value, relation=''):
    identifier = str(value)
    if identifier.isascii() and identifier.isdecimal():
        digits = identifier.lstrip('0') or '0'
        if len(digits) <= 19:
            pk = int(digits)
            if pk <= 9223372036854775807:
                return {f'{relation}pk': pk}
    return {f'{relation}slug': identifier}
