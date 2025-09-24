

def filter_forbidden(string: str, forbidden: str):
    valid = [word for word in string if word not in forbidden]
    return ''.join(valid)


sentence = "Once! upon, a time: there was a python!??!?!"
filtered = filter_forbidden(sentence, "!?:,.")
print(filtered)