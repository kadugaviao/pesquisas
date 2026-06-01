def pesquisa_fibonacci(arr, item):
    n = len(arr)

    fib1 = 0
    fib2 = 1
    fib = fib1 + fib2
    count = 0

    while fib < n:
        fib2 = fib1
        fib1 = fib
        fib = fib1 + fib2

    offset = -1

    while fib > 1:
        i = min(offset + fib2, n - 1)
        count += 1

        if arr[i] < item:
            fib = fib1
            fib1 = fib2
            fib2 = fib - fib1
            offset = i

        elif arr[i] > item:
            fib = fib2
            fib1 = fib1 - fib2
            fib2 = fib - fib1

        else:
            return f"O elemento {item} está na posição {i} da lista. A pesquisa levou {count} passos."       
         
    if fib1 and offset + 1 < n and arr[offset + 1] == item:
        count += 1
        return f"O elemento {item} está na posição {offset + 1} da lista. A pesquisa levou {count} passos."
    
    return "Elemento não está na lista..."

arr = [1, 3, 5, 7, 9]

print(pesquisa_fibonacci(arr, 9))
print(pesquisa_fibonacci(arr, 1))
print(pesquisa_fibonacci(arr, 5))
print(pesquisa_fibonacci(arr, 9))
print(pesquisa_fibonacci(arr, 4))