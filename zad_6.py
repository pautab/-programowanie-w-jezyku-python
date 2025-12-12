def merge_and_power(list1: list, list2: list) -> list:
    merged = list1 + list2                 # 1. łączymy listy
    unique = set(merged)                   # 2. usuwamy duplikaty
    result = []

    for number in unique:                  # potęga 3
        result.append(number ** 3)

    return result
print(merge_and_power([1, 2, 3], [3, 4, 5]))
