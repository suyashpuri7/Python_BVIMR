def is_pal(s):
    s=''.join(ch.lower() for ch in s if ch.isalnum())
    return s==s[::-1]
print(is_pal("Racecar"))
