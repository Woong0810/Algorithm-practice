array = [
       46,      82,      21,      58,      22,      54,      71,     215,      99,     227, 
       73,      24,      17,      44,     244,      78,      25,      66,      47,       3, 
       87,      33,     312,     242,      42,      61,     348,     346,      98,      92, 
       83,     100,      94,      40,       5,     458,     364,      26,      64,     635, 
       90,     489,      72,     504,      88,      97,     226,     218,     186,     268, 
]

def downHeap(root, size):
    lc = root * 2 + 1
    if lc >= size: return
    child = lc
    rc = root * 2 + 2
    if rc < size:
        if (array[rc] > array[lc]):
            child = rc
    if array[root] < array[child]:
        array[root], array[child] = array[child], array[root]
        downHeap(child, size)

def sort_heap():
    print('before:', array)
    count = len(array)
    
    last_parent_index = count // 2 - 1
    for n in range(last_parent_index, -1, -1):
        downHeap(n, count)
    last_sort_index = count - 1
    while last_sort_index > 0:
        array[0], array[last_sort_index] = array[last_sort_index], array[0]
        downHeap(0, last_sort_index)
        last_sort_index -= 1
        
    print('after :', array)

def main():
    sort_heap()

if __name__ == '__main__':
    main()
