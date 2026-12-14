def merge_sort(values: list[int]) -> list[int]:
    """返回按升序排列的新列表。"""
    result = values.copy()
    buffer = [0] * len(result)
    _sort_range(result, buffer, 0, len(result))
    return result


def _sort_range(result: list[int], buffer: list[int], start: int, end: int) -> None:
    if end - start < 2:
        return

    middle = (start + end) // 2
    _sort_range(result, buffer, start, middle)
    _sort_range(result, buffer, middle, end)

    # 两段衔接处已经有序时，可以跳过合并。
    if not (result[middle - 1] > result[middle]):
        return

    left, right = start, middle
    for index in range(start, end):
        # 相等时优先取左半段的元素，保留原有顺序。
        if right < end and (left == middle or result[left] > result[right]):
            buffer[index] = result[right]
            right += 1
        else:
            buffer[index] = result[left]
            left += 1

    result[start:end] = buffer[start:end]


# 兼容使用原函数名的调用。
bubble_sort = merge_sort


if __name__ == "__main__":
    numbers = [5, 1, 4, 2, 8, 2, -3]
    print("排序前：", numbers)
    print("排序后：", merge_sort(numbers))
