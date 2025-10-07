def IPS(a, n, x):
    i = 0
    j = n - 1
    while i < j:

        if a[i] + a[j] == x:
            return [a[i], a[j]]
        elif a[i] + a[j] < x:
            i += 1
        else:
            j -= 1

            
    return 0

a = [2, 3, 5, 8, 9, 10, 11]

ask = int(input("Enter a value: "))

print("Pair with the sum equal to {} is - {}".format(ask, IPS(a, len(a), ask)))