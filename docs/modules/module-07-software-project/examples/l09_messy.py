def f(a,b):
  x=0
  for i in a:
    if i>b: x=x+1
  return x
print(f([3,9,5,12],8))
