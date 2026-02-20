# initializing a tuple and array from a generator expretion
symbols = "$¢£¥€¤"
print(tuple(ord(symbol) for symbol in symbols))
import array
print(array.array("I",(ord(symbol) for symbol in symbols)))
