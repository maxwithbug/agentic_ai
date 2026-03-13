
# danda doc function
def dandaDoc(flavor = 'masala'):
    """
    This function represents a danda (।) symbol in Devanagari script.
    It is used to denote the end of a sentence or a verse in Hindi and other languages that use the Devanagari script.
    """
    chai = 'milktea'
    return flavor + ' ' + chai

print(dandaDoc.__doc__)
print(dandaDoc.__name__)


# help(len)