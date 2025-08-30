#====================Merge Sort=====================
# def merge(arr):
#     if len(arr)>1:
#         mid = len(arr)//2
#         left = arr[:mid]
#         right = arr[mid : ]
#         merge(left)
#         merge(right)
#
#         i=0
#         j=0
#         k=0
#
#         while i<len(left) and j<len(right):
#             if left[i]<right[j]:
#                 arr[k]=left[i]
#                 i+=1
#             else:
#                 arr[k]=right[j]
#                 j+=1
#             k+=1
#
#         while i<len(left):
#             arr[k]=left[i]
#             i+=1
#             k+=1
#         while j<len(right):
#             arr[k]=right[j]
#             j+=1
#             k+=1
#
#
# a = [33,45,38,2,14,16,8]
# merge(a)
# print(a)
#
#
#==============Quick sort====================
def quick(s,e):
    if s<e:
        pi_v = partition(s,e)
        quick(s,pi_v-1)
        quick(pi_v+1,e)

def partition(s , e):
    i = s
    j=e-1
    pivot = arr[e]

    while i<=j:
        while arr[i]<=pivot:
            i+=1
        while j>=0 and arr[j]>pivot:
            j-=1
        if i<j:
            arr[i],arr[j]=arr[j],arr[i]
    arr[e],arr[i]=arr[i],arr[e]
    return i
arr = [4,7,1,5,8,6,5]
quick(0,len(arr)-1)
print(arr)