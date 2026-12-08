print("hello world")
for i in range(5):
    print(i)

i = 0
while i < 5:
    print(i)
    i += 1

for i in range(1,11):
    print(i)

i = 1
while i < 10:
    print(i)
    i+= 1

for i in range(0,51,5):
    print(i)

for i in range(17,1,-2):
    print(i)

i = 10
while i <= 50:
    print(i)
    i += 10

total = 0
for i in range(1,5):
    total = total + i
    print(total)

total = 2
for i in range(1,6):
    total = total +(i*2)
    print(total)

for i in range(1,11):
    if i % 2== 0:
        print(i)

for i in range(1,11):
    if i % 2 != 0:
        print(i)

total = 0 
for i in range(1,11):
    if i % 2 ==0:
        total = total + i
        print(total)
    