def local_chai():
    yield 'masala chai'
    yield 'ginger chai'


def important_chai():
    yield 'macha imported chai'
    yield 'ulong imported chai'

def full_menu():
    yield from local_chai()
    yield from important_chai()


for chai in full_menu():
    print(chai)



