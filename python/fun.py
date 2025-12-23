# def human(genetic_name="Homo", species_name="sapiens"):
#  print(f'scientific name is {genetic_name} {species_name}')
  
# human()
# human(genetic_name="homes")


# fname="Prajwal"
# lname="Giri"
# print(f"its me {fname} {lname} from pokhara")


# def sum(a,b,c):
#  return a + b + c

# add = sum(3,5,9)
# print(add)


# def sum(a,b,c,d):
#  print("sum of the numbers", a+b+c+d)
#  function overriding ma error aauxa , euta object ko lagi matra target garxa
# sum(20, 20, 30)
# sum(2,5,7,9)


# args is tuple always
# def add(*args):
#  print(args)
#  print(type(args))

# add(1,2,3)
# add(1,2,3,4)
# add([1,2,3,4])

# def tup(*args):
#   sum = 0
#   for i in args:
#    sum=sum+i
#   print(f"sum of {len(args)}  number is {sum}")

# tup(1,2,3,4)

# def operation(operator, *args):
#    sum = 0
#    mul = 1
#    if(operator == "+"):
#      for i in args:
#        sum = sum + i
#      print(f"sum of {len(args)}  number is {sum}")
#    elif(operator =="*"):
#      for i in args:
#        mul = mul * i
#      print(f"multipication of {len(args)}  number is {mul}")
 

# operation("+", 1,2,3,4,5)
# operation("*", 1,2,3,4,5)
# operation("*", 4,5,6,7,8)
# operation("+", 3,5,7,9,1)
     


    # palindrome number
    # displaying first n fibonacci numbers
    # two sum problem


def details(**kwargs):
    print(kwargs)
    print(type(kwargs))
    # print(type(kwargs.items()))

details(name="Gandaki Uni", estd=2019)
details(name="TU", chancellor="PM", estd=1959)
details(name="PU", chancellor="PM", estd=1997)
    
