def binary_search(arr, value, low, hight):
    if low <= hight:
        mid = (low + hight) // 2
        if arr[mid] == value:
            index1,index2 = mid,mid
            while arr[index1] == arr[mid] and index1>=0:
                index1 -= 1
            while arr[index2] == arr[mid] and index2<len(arr):
                index2 += 1
            return index1+1, index2-1
        elif arr[mid] > value:
            return binary_search(arr, value, low, mid-1)
        else:
            return binary_search(arr, value, mid + 1, hight)
    return None,None

a = [2,62,6,8,3,6,8,3,5,7,4,6,4,6]
a.sort()
print(a)
value = 3
index1, index2 = binary_search(a,value,0,len(a)-1)

if index1 is not None:
    print(f"Tìm thấy giá trị {value} trong mảng: ")
    print("Các vị trí xuất hiện: ")
    for i in range(index1,index2+1):
        print(i," ",end="")
else:
    print(f"Không tìm thấy giá trị {value} trong mảng")

print()