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



                 