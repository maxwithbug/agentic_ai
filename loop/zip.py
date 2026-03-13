names = [ 'hitesgupta', 'john_doe', 'alice_wonderland' ]
bills = [ 250.75, 300.50, 150.00]

for name, bill in zip(names, bills):
    print(f"Customer: {name}, Bill Amount: ${bill:.2f}")    



    