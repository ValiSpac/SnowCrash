_
Another binary and token file. This time the binary has a encoded message and the binary is seams to be a encryption algorithm.
![[Pasted image 20240812123534.png]]
__
Trough ghidra we can see that the code has multiple debug, lib injection and tempering security checks, but we also have the algorithm used to encode, probably, the token file.
The algorithm for encoding would be the ASCII code + the character position.
_
We will try to make an script to decoded the file where we send the token file contents as argument:
```
└─$ cat decode.py                 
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

└─$ python3 decode.py $(cat token)
Decoded string: f3iji1ju5yuevaus41q1afiuq
```