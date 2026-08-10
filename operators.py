# 1. Simple Calculator

a = int(input('Enter first number: '))
b = int(input('Enter second number: '))

print('Addition:', a + b)
print('Subtraction:', a - b)
print('Multiplication:', a * b)
print('Division:', a / b)

# 2. Even or Odd

n = int(input('Enter a number: '))

if n % 2 == 0:
    print('Even')
else:
    print('Odd')

# 3. Largest of Two Numbers

a = int(input('Enter first number: '))
b = int(input('Enter second number: '))

if a > b:
    print(a, 'is larger')
else:
    print(b, 'is larger')

# 4. Check Range

n = int(input('Enter a number: '))

if 1 <= n <= 100:
    print('Inside range')
else:
    print('Outside range')

# 5. Assignment Operators

x = 10

x += 5
print(x)

x -= 3
print(x)

x *= 2
print(x)

x //= 4
print(x)
