def fibo():
    pad = {0:0, 1:1}
    def sub_func(n):
        if not n in pad:
            pad[n] = sub_func(n-1) + sub_func(n-2)
        return pad[n]
    return sub_func

if __name__ == '__main__':
    fn = fibo()
    print(fn(10))

