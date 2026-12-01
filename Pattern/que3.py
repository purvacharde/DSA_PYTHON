##que 3

'''
* * * * * 
  * * * * 
    * * * 
      * * 
        *
'''

n = int(input('Enter a no: '))
for i in range(0, n+1):
   for j in range(i):
       print('  ', end = '')
   for j in range(n-i):
       print('* ', end = '')
   print()