# 1
try:
    res=10/0
except ZeroDivisionError:
    print("Cannot divide by zero.")

try:
    int("abc")
except ValueError:
    print("Not a number")


#2
def safe_divide(a,b):
    try:
        res=a/b
    except ZeroDivisionError:
        return "division by zero"
    else:
        return res
    finally:
        print("done")

print(safe_divide(10,2))
print(safe_divide(10,0))


#3
def parse_int(s):
    try:
        return int(s)
    except ValueError as e:
        return "Invalid number"
    except TypeError as e:
        return "Wrong Type"

print(parse_int("2"))
print(parse_int("abc"))
print(parse_int(None))


# 4
class InsufficientFundsError(Exception):
    pass

def withdraw(balance,amount):
    if amount > balance :
        raise InsufficientFundsError(
            f"cannot withdraw {amount},available balance is only {balance};"
        )
    return balance-amount

try:
    new_balance=withdraw(100,150)
    print(f"Withdraw Successful. New balance : {new_balance}")
except InsufficientFundsError as e :
    print(f"Transaction failed: {e}")


# 5
payload = {"name": "Alice", "age": "25"}
def parse_user(payload):
    name=payload.get("name","").strip()
    if not name :
        return {"error":"name is required"}
    try:
        age=int(payload.get("age"))
    except (ValueError,TypeError):
        return {"error":"age must be a number"}
    return {"name":name,"age":age}
print(parse_user(payload))