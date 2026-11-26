# QUE - MATRIX ADDITION


a = [[1,2, 8],
    [5,6, 5],
    [3,4, 9]]

b = [[5,6, 5],
    [1,2, 8],
    [7,8, 8]]


def same_valid(a, b):
   if len(a) == len(b) and len(a)>0:
       l = len(a[0])
       for i in range(len(a)):
           if not (len(a[i]) == l and len(b[i]) == l):
               return False
           return True
       return True
   else:
       return False


# print(same_valid(a, b))



if same_valid(a, b):
   res = []
   for i in range(len(a)):
       res.append([])
       for j in range(len(a[0])):
           res[i].append(a[i][j] + b[i][j])
   print(res)
else:
   print('Matrix are not same')
                  