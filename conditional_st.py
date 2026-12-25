import os

from logger import logging


# Hey if this case happens , perform some action , elif if another case happens perform other some action
# else  if None of above case happend perform this action

# single condtion

v=1
if v<10:
    logging.info("yes")


v=1
if v>10:
    logging.info("yes")


v=1
if v>10:
    logging.info("yes")
else:
    logging.info("No")    



a=10
if a==11:
    logging.info("my condition is false")
else:
    logging.info("a==11 condtion was wrong")



a=10
if a==12:
    logging.info("we are trying to compare 10 with 12")

elif a==10:
    logging.info("we are trying to compare 10 with 10")

else:
    logging.info("all the a bove condtions was failed")        



city="kukatpally"

if city=="Hitechcity":
    logging.info("welcome to the IT companies")

elif city=="mumbai":
    logging.info("welcome to financial capital of india")

else:
    logging.info("all the above conditinas was wrong")



s1="ramu"
s2='loves'
s3="python"

if s1=="ramu":
    logging.info("yes , it is ramu")

elif s2=="python":
    logging.info("yes, it is python")

elif s3=="loves":
    logging.info("yes, it is loves")

else:
    logging.info("all the above condtions was wrong")



number1=-2
number2=9

if number1>0:
    if number2 <10:
        logging.info(number1+number2)

    else:
        logging.info("should be greater than 10")

elif number1<0:
    logging.info("this is negative number")

else:
    logging.info("this number is zero")



a=10

logging.info(a)


b=input("this  :")

logging.info(b)

logging.info(type(b))

c=input("this is :")


logging.info(c)

logging.info(type(c))


c=int(input("this is number :"))

logging.info(c)

logging.info(type(c))



d=float(input("this is float:"))

logging.info(d)

logging.info(type(d))



val=float(input("enter a floating number"))

logging.info(val)

if val>0:
    logging.info("this is positive number")
elif val==0:
    logging.info("enter value is Zero")
else:
    logging.info("enter value is negative number")   


a=10
if a<10 and a==10:
    logging.info("try to do something")

else:
    logging.info("the above condition fails")    



a="laxman"

if a=='laxman' or a=="LAXMAN":
    logging.info("this is laxman")
else:
    logging.info("above condition fails")    



a="laxman"

if a=='laxman' and a=="LAXMAN":
    logging.info("this is laxman")
else:
    logging.info("above condition fails")    


l=[1,2,3,7,"laxman",9.9,6+8j]


for i in l:
    if type(i)==int:
        logging.info(i)



### Truthy& Falsy
  # all values are considered "Truthy" except for the following which are falsy
# None,False ,0,0.0
# [ ] - an empty list
# { } -- an empty dict 
# () -- an empty tuple 
# " "  --an empty string 


if False:
    logging.info("what do you say?")
else:
    logging.info("I have nothing to say")    


if [ ]:
    logging.info("well i had a really bad day !")

else:
    logging.info("come on you aced your test")    


if {1:2,3:4}:
    logging.info(" this is true")
else:
    logging.info("this is false")    