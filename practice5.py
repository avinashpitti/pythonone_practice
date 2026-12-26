# 1
nums=[1,2,3,4,5,6,7,8,9,10]
sqs_of_odd=[x**2 for x in nums if x%2==1]
print(sqs_of_odd)

even_odd=["even" if x%2==0 else "odd" for x in nums]
print(even_odd)

# 2
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat=[num for row in matrix for num in row]
print(flat)
sqs_of_flat=[x**2 for x in flat]
print(sqs_of_flat)

# 3
words = ["apple", "banana", "cherry", "date", "fig"]
len_words={word:len(word) for word in words}
print(len_words)

filt={word:len(word) for word in words if len(word)>4}
print(filt)

index_map={i: word for i,word in enumerate(words,start=1)}
print(index_map)

# 4
nums = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
sqrs={n**2 for n in nums}
print(sqrs)
mods={n%3 for n in nums}
print(mods)

# 5
users = [
    {"name": "alice", "age": 25, "active": True},
    {"name": "bob", "age": 17, "active": True},
    {"name": "charlie", "age": 30, "active": False},
    {"name": "dave", "age": 22, "active": True},
]

active_adults=[u['name'].capitalize() for u in users if u["active"] and u['age']>=18]
print(active_adults)

active_users={u['name']:u['age'] for u in users if u["active"]}
print(active_users)

active_age=[u["age"] for u in users if u["active"]]
avg_age=sum(active_age)/len(active_age)
print(f"average age :{avg_age:.2f}")

