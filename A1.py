def IPS(a, n, x):
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            if a[i] + a[j] == x:
                return [a[i], a[j]]
            if a[i] + a[j] > x:
                break
            
    return 0

a = [2, 3, 5, 8, 9, 10, 11]

ask = int(input("Enter a value: "))

print("Pair with the sum equal to {} is - {}".format(ask, IPS(a, len(a), ask)))
        