nums=[1,2,3,4,5]
def sq(n):
   return n*n
print(list(map(sq,nums)))

n1=[1,2,3,4,5,6]
n2=[4,5,6,7,8,9]
result = map(lambda x, y: x + y, n1, n2)
print("list of results:",list(result))

for x ,y in zip(n1,n2[::-1]):
   print(x,y)

k=["hotel",'plane','food']
l=[10000,23145,12345]

p={k:l for k,l in zip(k,l)}
print(p)
