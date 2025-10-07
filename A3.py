m_v = 100000000

def PC(a, n, x):
    l, r, diff = 0, n-1, m_v
    while r > l:
        if abs(a[l] + a[r] - x) < diff:
            res_l = l
            res_r = r
            diff = abs(a[l] + a[r] - x)
        if a[l] + a[r] > x:
            r -= 1
        else:
            l += 1

    print('The closest pair to sum {} is {} and {}'.format(x, a[res_l], a[res_r]))

if __name__ == "__main__":
    a = [10, 22, 28, 29, 30, 40]
    n = len(a)
    x = 54
    PC(a, n, x)