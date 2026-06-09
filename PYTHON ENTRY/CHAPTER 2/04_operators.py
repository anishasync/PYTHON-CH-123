# Arithmetic Operators


a = 10 

b = 4 
c = a + b 
print(c)  # Addition: 14



        #  Assignment Operators

a = 4-2 
# where equal to sign is assignment operator. it assigns the value of 4-2 to variable a. so a will be equal to 2.
b = 6 
b -= 3
# where -= is an assignment operator. it subtracts 3 from the current value of b and assigns the result back to b. so b will be equal to 3.
print(a)
print(b)



# Comparison Operators always boolean value return garxa. they compare two values and return either True or False based on the comparison.
d = 5>4 
# where > is a comparison operator. it compares if 5 is greater than 4. since this condition is true, d will be assigned the value True.
print(d)
#  also not equal to operator !=, less than operator <, greater than or equal to operator >=, less than or equal to operator <= and so on.
z = 5 != 3
print(z)  # True, because 5 is not equal to 3

d = 5==5
print(d)  # True, because 5 is equal to 5



#logical operators are used to combine multiple conditions and return a boolean value based on the result of the combined conditions. they include and, or, not and so on.
 
x = True or False
# where or is a logical operator. it returns True if at least one of the conditions is
# physics ko tyo logical gates jastai ho. if both conditions are false then it will return false. since one of the conditions is true, x will be assigned the value True.
print(x)





# Truth table for or
# A     B     A or B
# True  True   True
# True  False  True
# False False  False
# False True   True


#  Truth table for and
# A     B     A and B
# True  True   True
# True  False  False
# False False  False
# False True   False


