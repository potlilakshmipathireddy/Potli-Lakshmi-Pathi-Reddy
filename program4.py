arr = [1,2,8,9,12,46,76,82,15,20,30]

result = {}

for x in range(1, 10):
    count = 0
    for n in arr:
        if n % x == 0:
            count += 1
    result[x] = count

print(result)
