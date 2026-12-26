square=lambda x:x**2 
print(square(5))

add=lambda a,b:a+b
print(add(3,4))

starts_with_a=lambda s:s.upper( ).startswith("A")
print(starts_with_a("Avinash"))
print(starts_with_a("Bob"))
print(starts_with_a("abhinav"))

#2
nums=[1,2,3,4,5]
squares=list(map(lambda x:x**2,nums))
print(squares)
int_values=list(map(lambda x:int(x),["1","2","3"]))
print(int_values)

#3
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens=list(filter(lambda x:x%2==0,nums))
print(evens)
greater_than_5=list(filter(lambda x:x>5,nums))
print(greater_than_5)

# 4
from functools import reduce
nums=[1,2,3,4,5]
prod=reduce(lambda acc,x:acc*x,nums)
print(prod)

maximum=reduce(lambda acc,x: acc if acc>x else x,[3, 7, 2, 9, 4])
print(maximum)

# 5
products = [
    {"name": "laptop", "price": 50000},
    {"name": "mouse", "price": 500},
    {"name": "monitor", "price": 12000},
    {"name": "keyboard", "price": 1500},
]

asc=sorted(products,key=lambda p:p['price'])
print("Ascending :")
for p in asc:
    print(f"{p['name']}: {p['price']}")

desc=sorted(products,key=lambda p:p['price'],reverse=True)
print("Descending :")
for p in desc:
    print(f"{p['name']} : {p['price']}")


expensive_names = list(
    map(lambda p: p["name"], filter(lambda p: p["price"] > 1000, products))
)
print("Products > 1000:", expensive_names)