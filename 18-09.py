# 1.WAP print factors of number

num=int(input("Enter a number: "))
for i in range(1, num + 1):
    if num % i == 0:
        print(i)

# Time Complexity: O(n)
# Space Complexity: O(1)

# 2 .print even numbers from 2 to 10 using while loop

num=int(input("Enter a number: "))
while num<=20:
    print(num)
    num+=2
    
# Time Complexity: O(1) constant 5 iterations
# Space Complexity: O(1)

# 3.sum of numbers from 1 to 5

num=int(input("Enter a number: "))
sum=0
for i in range(1,num+1):
    sum+=i
print(sum)

# Time Complexity: O(n) 5 iterations
# Space Complexity: O(1)

# 4. take a single string check the string is upper case or not if it is upper print upper else lower case

str1="123"
if "A"<=str1<="Z":
    print("Upper Case")
elif "a"<=str1<="z":
    print("Lower Case")
else:
    print("Enter valid string")
    
# Time Complexity: O(n)
# Space Complexity: O(1)

# 5.take a single char check that string upper or not if it is upper convert to lower else print it is already lower case

ch="a"
if ch.isupper():
    print(ch.lower())
else:
    print("Already Lower case")
    
# Time Complexity: O(1)
# Space Complexity: O(1)


def max_min_ele(list1):
    max_elem = list1[0]
    min_elem = list1[0]
    sum = 0
    for i in list1:
        sum += i
        if i>max_elem:
            max_elem = i
        if i<min_elem:
            min_elem=i
    print("Maximum element:",max_elem)
    print("Minimum element:", min_elem)
list1 = [1, 2, 3, 4, 5, 9, -32, -45]
max_min_ele(list1)

    
# Time Complexity: O(n)
# Space Complexity: O(1)