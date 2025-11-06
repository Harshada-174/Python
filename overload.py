
#method overloading using default agruments
class Calculator:
    def add(self,a,b=0,c=0):
        return a+b+c

cal = Calculator()
print(cal.add(5))    # Only one agrument
print(cal.add(2,10))     #Two argumnet
print(cal.add(2,3,5))    #Three argumnet

