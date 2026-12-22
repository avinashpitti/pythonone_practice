fruits=["apple", "banana", "cherry", "dates"]
print(f"first element : {fruits[0]} and last element : {fruits[-1]}")
print(f"length of fruits is {len(fruits)}")
print(f"elements at index 1 and 2 is {fruits[1:3]}")
print(fruits[::-1])

#2
nums=[10,20,30]
nums.append(40)
print(nums)
nums.insert(1,15)
print(nums)
nums.remove(20)
print(nums)
print(nums.pop())
print(nums)

# 3
scores = [88, 45, 92, 67, 45, 99]
print(sorted(scores))
print(scores)
print(scores.index(45))
print(scores.count(45))

scores.sort(reverse=True)
print(scores)
print(f"max_score : {max(scores)} and minimum_score : {min(scores)}")

# 4
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_nums=[n for n in nums if n%2==0]
print(even_nums)
sqrs=[n**2 for n in even_nums]
print(sqrs)
fact=[f"{n}!" for n in nums]
print(fact)

# 5
user_ids = ["101", "102", "103", "104"]
print(user_ids)
int_ids=[int(id) for id in user_ids]
print(int_ids)
filt=[id for id in int_ids if id <= 103]
print(filt)