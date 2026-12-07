n=int(input("Enter a no. " ))
temp=n
tempo=n
total=0
count=0
while(temp>0):
  count+=1
  temp//=10
print(count)

while tempo>0:
  rem=tempo%10
  total+=rem**count
  tempo//=10
if total==n:
  print("Armstrong")
else:
  print("Not Armstrong")