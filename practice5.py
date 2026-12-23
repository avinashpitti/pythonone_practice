# 1
user = {"name": "Avinash", "age": 22, "city": "Delhi"}
print(user["name"])

print(list(user.keys()))
print(list(user.values()))
print(list(user.items()))

user.update({"email":"avinash@gmail.com"})
print(user)
user.update({"age":23})
print(user)
print(user.pop("city"))
print(user)

# 2

user={"name" : "Avinash"}
# user["age"] # keyerror
print(user.get('age')) # It returns nothing
print(user.get('age','not provided')) # It returns not provided
if "name" in user:
    print(user['name'])


# 3

prices = {"apple": 50, "banana": 20, "cherry": 80}
for key, value in prices.items():
    print(f"{key} costs {value}")

total=0
for key,value in prices.items():
    total+=value
print(f"Total : {total}")

    
max_item=""
max_value=0
for key,value in prices.items():
    if value > max_value :
        max_item=key
        max_value=value
print(f"most expensive item : {max_item} ({max_value})")


#4
nums = [1, 2, 3, 4, 5]
dict1={n:n**2 for n in nums}
print(dict1)

even_odd={n : "even" if n%2==0 else "odd" for n in nums}
print(even_odd)


#5
response = {
    "status": "ok",
    "data": {
        "users": [
            {"id": 1, "name": "Alice", "role": "admin"},
            {"id": 2, "name": "Bob", "role": "user"},
            {"id": 3, "name": "Charlie", "role": "user"},
        ]
    }
}

print(response["data"]["users"][0]["name"])

users=response["data"]["users"]
for user in users:
    print(user["name"])

count=0
for user in users:
    if user["role"]=="user":
        count+=1
print(count)

print(response.get("errors", "none"))   # → none
print(response.get("meta", {}).get("users", [])) # -> []