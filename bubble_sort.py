def bubble_sort(values: list[int]) -> list[int]:
    """返回按升序排列的新列表。"""
    result = values.copy()

    # 每轮把待排序部分的最大值移到右端，因此下一轮少比较一项。
    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for index in range(end):
            # 相邻元素逆序时交换，相等元素保留先后顺序。
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True

        # 一轮没有发生交换，说明剩余元素已有序。
        if not swapped:
            break

    return result


if __name__ == "__main__":
    numbers = [5, 1, 4, 2, 8, 2, -3]
    print("排序前：", numbers)
    print("排序后：", bubble_sort(numbers))
