def count_even_odd(nums):
    if not nums:
        return {'even': 0, 'odd': 0}

    even = 0
    odd = 0
    for item in nums:
        try:
            n = int(item)
        except (ValueError, TypeError):
            continue
        if n % 2 == 0:
            even += 1
        else:
            odd += 1
    return {'even': even, 'odd': odd}


if __name__ == '__main__':
    demo_input = [10, 15, 22, 3, 'a', None]
    counts = count_even_odd(demo_input)
    print(f"Input: {demo_input}") 
    print(f"Counts: {counts}")
