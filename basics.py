# Python Data Types with Examples

# -------------------------
# 1. Numeric Types
# -------------------------

# int (Integer)
a = 10
b = -5
print("int:", a, b)

# float (Decimal)
x = 3.14
y = -0.99
print("float:", x, y)

# complex
z = 2 + 3j
print("complex:", z)


# -------------------------
# 2. Text Type
# -------------------------

# str (String)
name = "Pardeep"
message = 'Hello World'
print("string:", name, message)


# -------------------------
# 3. Boolean Type
# -------------------------

# bool
is_active = True
is_admin = False
print("bool:", is_active, is_admin)


# -------------------------
# 4. Sequence Types
# -------------------------

# list (mutable)
arr = [1, 2, 3]
arr.append(4)
print("list:", arr)

# tuple (immutable)
t = (1, 2, 3)
print("tuple:", t)


# -------------------------
# 5. Mapping Type
# -------------------------

# dict
user = {"name": "Pardeep", "age": 25}
user["city"] = "Delhi"
print("dict:", user)


# -------------------------
# 6. Set Types
# -------------------------

# set (unique values)
s = {1, 2, 3, 3}
print("set:", s)   # duplicates removed


# -------------------------
# 8. None Type
# -------------------------

# NoneType
x = None
print("NoneType:", x)


# -------------------------
# 1. IF, ELIF, ELSE
# -------------------------


new_age = 19

if new_age <= 18:
    print("Minor")

else:
    print("Adult")

# -------------------------
# 2. FOR LOOP
# -------------------------

# loop through list
numbers = [1, 2, 3, 4]

for num in numbers:
    print("for loop:", num)
    
for i in numbers:
    print("Multiplying by 2 ", i * 2)


# loop using range
for i in range(1, 5):
    print("range loop:", i)

# -------------------------
# 3. WHILE LOOP
# -------------------------

count = 1

while count <= 3:
    print("while loop:", count)
    count += 1










