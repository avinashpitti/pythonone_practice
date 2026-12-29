#1
import math
print(math.sqrt(16))
print(math.pi)
print(math.floor(3.7))

import random
print(random.randint(1,10))
print(random.choice(['a','b','c']))
nums=[1,2,3,4]
random.shuffle(nums)
print(nums)

import os
print(os.getcwd())
print(os.path.join("folder","file.txt"))
print(os.path.exists("test.txt"))


# 2
import math as m
from math import sqrt,pi
from random import randint

print(m.sqrt(25))
print(sqrt(25))
print(pi)
print(randint(1,5))


# 3
from helpers import add,is_even,PI

print(add(22,32))
print(is_even(33))
print(PI)


#4
import helpers
print("print something")
# now i see only print something is displaying main.py
# helpers.py run directly in helpers.py

#5
import os
port=os.environ.get("PORT", "8000") 
print(f"Running on port {port}")

os.environ["APP_NAME"] = "myapp"
app_name = os.environ.get("APP_NAME", "default")
# app_name=os.environ["MISSING_KEY"] it gives keyerror
# using .get we receive default fall back value
print(f"app name :{app_name}")
