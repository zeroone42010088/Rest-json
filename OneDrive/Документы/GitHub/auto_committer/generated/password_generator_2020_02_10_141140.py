import random, string
print('Generated password:', ''.join(random.choices(string.ascii_letters + string.digits, k=12)))
