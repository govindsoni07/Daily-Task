def uniqueOccurrences(arr):
    # Write your solution here
    uniq={}
    for i in arr:
        if i in uniq:
            uniq[i]+=1
        else:
            uniq[i]=1
    seen=[]
    for i in uniq.values():
        if i in seen:
            return False
        seen.append(i)
    return True

print(uniqueOccurrences([1,2,2,3,1,2,3,4,4,]))