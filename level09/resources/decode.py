import sys

def decode(encoded_bytes):
    decoded_str = ""
    for index, byte in enumerate(encoded_bytes):
        original_char = chr((byte - index))
        decoded_str += original_char
    return decoded_str

encoded_string = sys.argv[1].encode("utf-8", errors="surrogateescape")
decoded_string = decode(encoded_string)
print("Decoded string: " + decoded_string)
