# 1
with open("test.txt","w",encoding='utf-8') as f:
    f.write("Hello, world!\nsecond line")

with open("test.txt","r",encoding="utf-8") as f:
    print(f.read())

with open("test.txt","r",encoding="utf-8") as f:
    for line_num,line in enumerate(f,start=1):
        print(f"{line_num}:{line.strip()}")

# 2

with open("test.txt",'a',encoding='utf-8') as f :
    f.write("\nThird line\n")

with open("test.txt",'r',encoding="utf-8") as f:
    print(f.read())

# 3
import json
user={"name": "Avinash", "age": 22, "skills": ["python", "web"]}
with open("user.json","w",encoding="utf-8") as f :
    json.dump(user,f,indent=2)

with open("user.json","r",encoding="utf-8") as f:
    data=json.load(f)
    print(data)
    print(data["skills"])


# 4

try:
    with open("nonexistent.txt","r",encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError:
    print("File not found error")

try:
    data=json.loads("{bad json}")
    print(data)
except json.JSONDecodeError:
    print("Invalid json")

#5


def load_config(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {"debug": False, "port": 8000}
    except json.JSONDecodeError:
        return {"error": "invalid config"}


with open("bad.json", "w", encoding="utf-8") as f:
    f.write("{bad}")

print("Valid:", load_config("user.json"))
print("Missing:", load_config("missing.json"))
print("Invalid:", load_config("bad.json"))