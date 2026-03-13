

# lamda function to filter out sugar from chai ingredients
# why we use lamda function here?
# because it is a small function and we can define it in a single line



chai = [ "milk", "sugar", "tea leaves", "water" ]


strong_chai = list( filter( lambda ingredient: ingredient != "sugar", chai ) )
print( strong_chai )

print( "------------------" )