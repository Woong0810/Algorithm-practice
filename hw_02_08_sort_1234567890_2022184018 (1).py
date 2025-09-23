array = [
       46,      82,      21,      58,      22,      54,      71,     215,      99,     227, 
       73,      24,      17,      44,     244,      78,      25,      66,      47,       3, 
       87,      33,     312,     242,      42,      61,     348,     346,      98,      92, 
       83,     100,      94,      40,       5,     458,     364,      26,      64,     635, 
       90,     489,      72,     504,      88,      97,     226,     218,     186,     268, 
]

# 일반 버블 정렬이 아닌 최적화된 버블 정렬을 구현하는데에 있어 AI의 도움을 받음
# last로 이미 정렬한 인덱스를 제외하고 비교횟수를 줄일 수 있다는 점은 알았으나 코드로 구현하는데에 있어 도움을 받음
def sort_bubble(arr):
    a = arr[:]
    end = len(a) - 1
    while end > 0:
        last = 0
        for i in range(end):
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                last = i + 1
        end = last - 1 if last else 0
    print('=' * 60)
    print(f'before: {arr}')
    print(f'after : {a}')

def sort_select(arr):
    a = arr[:]
    count = len(a)
    for i in range(count):
        min_at = i
        min_value = a[i]
        for j in range(i + 1, count):
            if a[j] < min_value:
                min_value = a[j]
                min_at = j
        if min_at != i:
            a[i], a[min_at] = a[min_at], a[i]
    print('=' * 60)
    print(f'before: {arr}')
    print(f'after : {a}')

def sort_insert(arr):
    a = arr[:]
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    print('=' * 60)
    print(f'before: {arr}')
    print(f'after : {a}')

# C++로 Shell Sort 알고리즘을 작성했던 경험이 있어 Shell Sort 함수 내부에서 Insert Sort 함수를 호출하는 방법으로 진행하려 했으나 실패
# AI의 도움을 받아 range를 이용해 매우 간편하게 내부에서 간단한 Insert Sort를 구현해서 가능하다는 것을 깨달음
def sort_shell(arr):
    a = arr[:]
    n = len(a)
    gaps = [23, 10, 4, 1]

    for gap in gaps:
        if gap > n:
            continue
        for i in range(gap, n):
            temp = a[i]
            j = i
            while j >= gap and a[j - gap] > temp:
                a[j] = a[j - gap]
                j -= gap
            a[j] = temp
    print('=' * 60)
    print(f'before: {arr}')
    print(f'after : {a}')

def main():
    sort_bubble(array[:])
    sort_insert(array[:])
    sort_select(array[:])
    sort_shell(array[:])

if __name__ == '__main__':
    main()
