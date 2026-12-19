import random
import string

Characters = string.ascii_letters + string.digits + string.punctuation
Characters = list(Characters)
Key = Characters.copy()
random.shuffle(Key)
