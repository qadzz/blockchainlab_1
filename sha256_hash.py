import hashlib

data = input("Enter some text: ")
data_bytes = data.encode()

hash_object = hashlib.sha256(data_bytes)
hash_value = hash_object.hexdigest()

print("Original Data:", data)
print("SHA-256 Hash:", hash_value)
