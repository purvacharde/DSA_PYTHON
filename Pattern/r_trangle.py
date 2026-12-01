'''
* 
* * 
* * * 
* * * * 
'''

# method 1
for i in range(1, 4+1):
    print('* ' * i)



# method 2
for i in range(1, 4+1):
    for j in range(1, i+1):
        print('* ', end = '')
    print()



# method 3
# n = int(input('Enter a no: '))
n = 4
i = 1
while i <= n:
    print('* ' * i)
    i += 1
