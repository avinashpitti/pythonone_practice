# 1

s="webdeveloper"
print(s[:3])
print(s[-4:])
print(s[3:7])
print(s[::-1])

# 2

name=" Avinash Kumar "
name=name.strip().upper().replace("KUMAR","K").split()
name="-".join(name)
print(name)

# 3

price=1499.5
Discount=0.15
after_disc=price-(price*Discount)
print(f"Price :{price:.2f}")
print(f"after-disc :{after_disc : .2f}")
print(f"Discount :{Discount:.0%}")


# 4
email=input("Enter an email address :  ")
email=email.strip().lower()
if "@" in email and "." in email.split("@")[-1]:
    print(f"Valid email :{email}")
else:
    print("Invalid email")


# 5

text = "the quick brown fox jumps over the lazy dog"
print(text.count("the"))
print(text.find("fox"))
print("cat" in text)
print(text.startswith("the") and text.endswith("dog"))