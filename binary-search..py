def binary_search(sorted_list, target):
    left, right = 0, len(sorted_list) - 1  # 5
    while left <= right:
        mid = (left + right) // 2
        if sorted_list[mid] == target:
            return mid
        elif sorted_list[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return None


# ตัวอย่างการใช้งาน
my_list = [1, 3, 5, 7, 9, 11]
index = binary_search(my_list, 7)
print(my_list[index])  # INDEX
