def linear_search(arr, target):
    for i in range(len(arr)):#i=0
        if arr[i] == target:
            return i
    return-1
arr=[1,2,3,4,5]
target=3
result=linear_search(arr,target)
print(result)

arr=list(map(int,input().split()))
target=int(input())
for i in range(len(arr)):
    if arr[i]==target:
        print(i)
        break
    else:
        print(-1)
        
def count_occurrences(arr, target):
    count = 0

    for num in arr:
        if num == target:
            count += 1
    return count


arr = [10, 20, 10, 30, 10, 40]
target = 10

result = count_occurrences(arr, target)
print(result)

def first_occurence(arr,target):
    for i in range(len(arr)):
        if arr[i]==target:
            return i
    return-1
arr=[15,25,15,35,45,15]
target=15
result=first_occurence(arr,target)
print(result)

def find_all_occurrences(arr, target):
    result = []
    for i in range(len(arr)):
        if arr[i] == target:
            result.append(i)
    return result

arr=[15,25,15,35,45,15]
target=15
result=find_all_occurrences(arr,target)
print(result)