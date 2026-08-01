elecUnits= int(input("Enter the number of Electricity Units:"))

def calcUnitsPrice(n):
    if(n>0):
        if(n<=100):
            price=n*5
        elif(n>100 & n<=250):
            price=((n-100)*10)+500
        elif(n>250):
            price=500+1500+(n-250)*15
        print(price)
    else:
        print("Invalid")

calcUnitsPrice(elecUnits)