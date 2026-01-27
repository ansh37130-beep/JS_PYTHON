p= float (input ("Enter the principal amount:")) 
r=float(input("Enter the rate of interest:"))
t=float(input("Enter the time(in years):"))

si=(p*r*t)/100
   print("Simple Interest is:",si)
   a= int(input("Enter first number:"))
   b= int(input("Enter secound number:"))

   if a>b:
       print("Maximum number is:",a)
    else:
        print("Maximum number is:",b)
    for i in range (1,6):
        print(i)
    s=input("Enter a string:")
    length= len(s)
    print("Length of the string is:",length)
    print("Welcome to python!")
    s= input ("Enter a string:")

    print("First Character is:",s[0])
    s=input("Enter a string:")

    print("Last character is:", s[-1])
    num= int(input("Enter a number:"))

    if num >0:
       print("Postive number")
    elif num < 0:
        print("Negative number")
    else:
        print("Zero")
        #Input three numbers
        num1= float(input("Enter First Number:"))
        num2= float(input("Enter secound number:"))
        num3= float(input("Enter third number"))

        #Calculate sum
        total=num1 + num2 + num3 

        #Display result
        print("The sum of three numbers is:",total)
        name= input("Enter your Name:")
        print("Hello,",name)