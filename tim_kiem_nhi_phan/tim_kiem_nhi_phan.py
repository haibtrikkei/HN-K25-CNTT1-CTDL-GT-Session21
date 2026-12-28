def binary_search(arr, value):
    low, hight, step = 0, len(arr)-1, 0

    while low <= hight:
        step += 1
        mid = (low + hight) // 2
        if arr[mid] == value:
            return mid, step
        elif arr[mid] > value:
            hight = mid - 1
        else:
            low = mid + 1
    return None, step


a = ["Cường","Nam","Bình","Tiến","Đức","Ngọc"]
a.sort()
print(a, end="")

name = input("\nNhập vào tên cần tìm: ")

index, step = binary_search(a, name)

if index is not None:
    print(f"Tìm thấy {name} ở vị trí: {index}")
    print(f"Số lần tìm kiếm: {step}")
else:
    print(f"Không tìm thấy {name} trong danh sách")