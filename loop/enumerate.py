from operator import index


orders = ["Green Tea", "Black Tea", "Oolong Tea", "Herbal Tea"]

for tea in orders:
    print(f"Preparing your order: {tea}")

print("All tea orders have  been prepared.")


# enumerate examplefor index, tea in enumerate(orders, start=1):
for index, item in enumerate(orders, start=1):
    print(f"Order {index}: {item}")  