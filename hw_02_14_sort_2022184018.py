names = [
    "박찬웅",
    "김민준", "이도현", "박서준", "정현우", "최지호",
    "장우진", "윤태현", "조민성", "오준호", "한시우",
    "김서연", "이지민", "박하윤", "정다은", "최예린",
    "장수아", "윤지아", "조하늘", "오소율", "한은채",
    "서지후", "배도윤", "임하람", "강유진", "노은서",
    "문채린", "신예준", "류아린", "홍지호", "곽서현"
]

MY_NAME = "박찬웅"

def sort_insert(arr, start, end_inclusive):
    for i in range(start + 1, end_inclusive + 1):
        v = arr[i]
        j = i - 1
        while j >= start and arr[j] > v:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = v
    if start == 0 and end_inclusive == len(arr) - 1:
        print(arr.index(MY_NAME))

def sort_merge(arr, start, end_inclusive):
    is_whole = (start == 0 and end_inclusive == len(arr) - 1)
    if end_inclusive <= start:
        if is_whole:
            print(arr.index(MY_NAME))
        return
    if end_inclusive < start + 5:
        sort_insert(arr, start, end_inclusive)
        return
    mid = (start + end_inclusive) // 2
    sort_merge(arr, start, mid)
    sort_merge(arr, mid + 1, end_inclusive)
    merge(arr, start, mid + 1, end_inclusive)
    if is_whole:
        print(arr.index(MY_NAME))

def merge(arr, left, right, end):
    merged = []
    l, r = left, right
    while l < right and r <= end:
        if arr[l] <= arr[r]:
            merged.append(arr[l]); l += 1
        else:
            merged.append(arr[r]); r += 1
    while l < right:
        merged.append(arr[l]); l += 1
    while r <= end:
        merged.append(arr[r]); r += 1
    arr[left:end+1] = merged

from random import randint

def sort_quick(arr, start, end_inclusive):
    is_whole = (start == 0 and end_inclusive == len(arr) - 1)
    if start >= end_inclusive:
        if is_whole:
            print(arr.index(MY_NAME))
        return
    if end_inclusive - start + 1 <= 5:
        sort_insert(arr, start, end_inclusive)
        return
    p = partition(arr, start, end_inclusive)
    sort_quick(arr, start, p)
    sort_quick(arr, p + 1, end_inclusive)
    if is_whole:
        print(arr.index(MY_NAME))

def partition(a, left, right):
    pivot = a[randint(left, right)]
    i = left - 1
    j = right + 1
    while True:
        i += 1
        while a[i] < pivot:
            i += 1
        j -= 1
        while a[j] > pivot:
            j -= 1
        if i >= j:
            return j
        a[i], a[j] = a[j], a[i]

def main():
    last = len(names) - 1

    arr = names[:]
    print('=' * 60)
    print(f'ME< {arr}')
    sort_merge(arr, 0, last)
    print(f'ME> {arr}')

    arr = names[:]
    print('=' * 60)
    print(f'QU< {arr}')
    sort_quick(arr, 0, last)
    print(f'QU> {arr}')

if __name__ == '__main__':
    main()
