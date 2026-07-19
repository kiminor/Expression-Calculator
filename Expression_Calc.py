
n=input("Enter a Expression:")
a=n.replace("+"," + ").replace("-"," - ").replace("*"," * ").replace("/"," / ")
b=a.split()
print("Initial List:",b)
 
def priority(c): 
    i=0
    while i<len(c):
        if c[i]=="*":
            result = int(c[i-1]) * int(c[i+1])
            c[i-1:i+2]=[str(result)]
            i=0
        elif c[i]=="/":
            result = int(c[i-1]) / int(c[i+1])
            c[i-1:i+2]=[str(result)]
            i=0
        else:
            i+=1
    return c    

def Basics(c): 
    i=0
    while i<len(c):
        if c[i]=="+":
            result = int(c[i-1]) + int(c[i+1])
            c[i-1:i+2]=[str(result)]
            i=0
        elif c[i]=="-":
            result = int(c[i-1]) - int(c[i+1])
            c[i-1:i+2]=[str(result)]
            i=0
        else:
            i+=1
    return c

b=priority(b)
b=Basics(b)

final=b[0]
print("Finla answer:",final)
            
                     
        

