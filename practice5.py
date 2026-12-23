#1
fruits = ["apple", "banana", "cherry"]

for index,fruit in enumerate(fruits):
    print(f"{index}:{fruit}")

#2
names = ["Alice", "Bob", "Charlie"]
for index,name in enumerate(names):
    print(f"{index}.{name}")


#3
n=0
while n < 20 :
    n+=1
    if n==15:
        break
    if n % 3 ==0:
        continue
    print(n)

#4
keys = ["name", "age", "city"]
values = ["Avinash", 22, "Delhi"]

user=dict(zip(keys,values))
print(user)

for key,value in zip(keys,values):
    print(f"{key}={value}")


# 5
products = [
    {"name": "laptop", "price": 50000, "in_stock": True},
    {"name": "mouse", "price": 500, "in_stock": True},
    {"name": "monitor", "price": 12000, "in_stock": False},
    {"name": "keyboard", "price": 1500, "in_stock": True},
]

for product in products:
    if product["in_stock"]:
        print(product["name"])


total_price=0
for product in products:
    if product["in_stock"]:
        total_price+=product["price"]
print(total_price)

max_price=0
max_item=""
for product in products:
    if product["in_stock"] and product["price"] > max_price:
        max_price=product["price"]
        max_item=product["name"]
print(max_item)
