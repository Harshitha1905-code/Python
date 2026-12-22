#bubble sort
def bubblesort(arr): #1 6 3 4 5 2
    n = len(arr)#6
    
    for i in range(n): #i=6-->0,1,2,3,4
        for j in range(0, n-i-1): #0->6-4-1=0->1: 0
            if arr[j]>arr[j+1]: # a[1]>a[2]
                arr[j], arr[j+1] = arr[j+1], arr[j]#6,5=5,6->5,2=2,5->4,2=2,4->3,2=2,3
                
                    

    return arr
        
arr = list(map(int,input().split()))
print(bubblesort(arr))
