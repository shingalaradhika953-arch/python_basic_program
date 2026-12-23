# 1. Print Name, Age and City
name = "Radhika"
age = 19
city = "Valsad"
print("Name:", name, "Age:", age, "City:", city)


# 2. Sum of Two Numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("Sum =", a + b)


# 3. Celsius to Fahrenheit
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print("Fahrenheit =", fahrenheit)


# 4. Name in Uppercase
name = "Radhika"
print(name.upper())


# 5. Calculate Current Age
birth_year = int(input("Enter your birth year: "))
current_year = 2026
print("Your age is:", current_year - birth_year)


# 6. Swap Two Variables
a = 10
b = 20
a, b = b, a
print("a =", a)
print("b =", b)


# 7. Area of Rectangle
length = float(input("Enter length: "))
width = float(input("Enter width: "))
print("Area =", length * width)


# 8. Positive or Negative

num = int(input("Enter a number: "))

if num > 0:
    print("Positive Number")
elif num < 0:
    print("Negative Number")
else:
    print("Zero")


# 9. Average of Two Numbers

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

average = (a + b) / 2

print("Average =", average)