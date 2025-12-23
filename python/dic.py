details = {
    'name':"prajwal",
    'address':"Pokhara 32"

}
print (details)
details["contact"] = '1234546778'
print(type(details["contact"]))
details['name']='sameer'
print(details)

a=(details.keys())
print(a)
print(type(a))


b=(details.values())
print(b)
print(type(b))

c=(details.items())
print(c)
print(type(c))