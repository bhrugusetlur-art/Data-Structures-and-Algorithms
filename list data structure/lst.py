import ctypes  # provides low-level arrays
def make_array(n):
    return (n * ctypes.py_object)()

class ArrayList:
    def __init__(self):
        self.data_arr = make_array(1)
        self.n = 0 # actual length
        self.capacity = 1 # capacity

    def __len__(self): #len(mlst)
        # to do
        return self.n
        #pass

    def append(self, val):
        if (self.n == self.capacity):
            self.resize(2*self.capacity)
            #self.resize(self.capacity+100)
        self.data_arr[self.n]= val
        self.n += 1

    def resize(self, new_size):
        # to do
        temp_arr = make_array(new_size)
        for i in range(self.n):
            temp_arr[i] = self.data_arr[i]
        self.data_arr = temp_arr
        self.capacity = new_size
        #pass

    def __getitem__(self, ind): #x= mlst[ind]

        if (ind < 0):
            ind = self.n+ind
        if (ind >=0 and ind <= self.n-1):
            return self.data_arr[ind]
        else:
            raise IndexError("Index out of range!!!")

        # to do
        #pass

    def __setitem__(self, ind, val): #mlst[ind] = val
         # to do
        if (ind < 0):
            ind = self.n+ind
        if (ind >=0 and ind <= self.n-1):
            self.data_arr[ind] = val
        else:
            raise IndexError("Index out of range!!!")
         #pass

    def __iter__(self): # you are making your arraylist a iterable object
        # to do
        for i in range(self.n):
            yield self.data_arr[i]
        #pass

        # for each in mlst:

    def extend(self, iter_collection):
        for each in iter_collection:
            self.append(each)

        #pass

    def __repr__(self):
        data_as_strings = [str(self.data_arr[i]) for i in range(self.n)]
        return '[' + ', '.join(data_as_strings) + ']'

    def index(self, val):
        # we will do in class
        # Return the index of first occurrence of element val,
        # if not found in the ArrayList return None.
        # Your code

        for i in range(len(self)):
            if(self.data_arr[i] == val):
                return i
        return None
        #pass

    def count(self, val):
        # we will do in class
        # return how many times element val is present in the ArrayList
        # to do
        count = 0
        for each in self:
            if each == val:
                count += 1

        return count

    def is_empty(self):
        # return True if ArrayList is empty, other wise return False
        # to  do
        return len(self) == 0
        #pass

    def pop(self, ind = -1):
        if (not (-self.n <= ind <= self.n - 1)):
            raise IndexError('invalid index')
        if (ind < 0):
            ind = self.n + ind
        elem = self.data_arr[ind]
        for i in range(ind+1, self.n):
            self.data_arr[i-1] = self.data_arr[i]
        self.data_arr[self.n - 1] = None
        self.n -= 1
        if (self.n < self.capacity // 4):
            self.resize(self.capacity // 2)
        return elem

    def reverse(self):
        pass

    def insert(self, ind, val):
        pass


    def __add__(self, other): # lst3 = lst1 + lst2
        # to do
        new_mlst = ArrayList()
        new_mlst.extend(self)
        new_mlst.extend(other)
        return new_mlst

        #pass

    def __iadd__(self, other): # lst1 += lst2

        # to do
        self.extend(other)
        return self
        #pass

    def __mul__(self, times): # mlst2 = mlst2 * 3
        # to do
        new_mlst = ArrayList()

        for i in range(times):
            new_mlst.extend(self)
        return new_mlst


    def __rmul__(self, times):
        return self * times


mlst1 = ArrayList() #

mlst1.append(10)

for i in range(5):
    mlst1.append(i)

print(mlst1) #__repr__

mlst1[2] = 2000 #__setitem__
x = mlst1[4] #__getitem__
print(mlst1) #__repr__
print(x)


mlst1.extend("abc")
print(mlst1) #__repr__

"""
for each in mlst1:
    print(each)
"""

