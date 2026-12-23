score=78
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
elif score >= 60:
    print("D")
else:
    print("F")

# 2
age=17
print("adult" if age>=18 else "minor")

# 3
is_logged_in = True
is_admin = False
has_permission = True

allowed= is_logged_in and (is_admin or has_permission)
print(allowed)
print(not is_logged_in)

# 4
command="start"
match command:
    case "start":
        print("starting")
    case "stop":
        print("stopping")
    case "restart":
        print("restarting")
    case _:
        print("Unknown Command")


# 5
method = "POST"
path = "/api/users"
is_authenticated = True

if method=="GET" and path.startswith("/api/"):
    print("Public API GET allowed")
elif method=="POST" and is_authenticated:
    print("Authenticated POST allowed")
elif method=="POST" and not is_authenticated:
    print("401 Unauthorized")
else:
    print("404 Not Found")


        