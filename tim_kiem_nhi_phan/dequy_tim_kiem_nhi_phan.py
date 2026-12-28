def binary_search(arr, value, low, hight):
    if low <= hight:
        mid = (low + hight) // 2
        if arr[mid] == value:
            return mid
        elif arr[mid] > value:
            return binary_search(arr, value, low, mid-1)
        else:
            return binary_search(arr, value, mid + 1, hight)
    return None

a = [2,5,2,5,7,3,4,7,2]
a.sort()
print("Mảng ban đầu: ")
print(a)

value = 6
if binary_search(a,value,0,len(a)-1) is not None:
    print(f"Tìm thấy phần tử {value} trong mảng")
else:
    print(f"Không tìm thấy phần tử {value} trong mảng")