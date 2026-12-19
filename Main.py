import random
import string

Characters = string.ascii_letters + string.digits + string.punctuation + " "
Characters = list(Characters)
Key = Characters.copy()
random.shuffle(Key)

#Encryption Logic
Plain_text = input("Please enter the text you wish to encrypt: ")
Encrypted_text = ""
for text in Plain_text:
    index = Characters.index(text)
    Encrypted_text += Key[index]
print(f"Plain Text: {Plain_text}")
print(f"Encrypted Text: {Encrypted_text}")