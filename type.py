from time import *
import random as r

def mistake(partest,usertest):
    error = 0
    for i in range(len(partest)):
        try:
           if partest[i] !=usertest[i]:
               error = error + 1
        except:
            error = error + 1
    return error         

def speed_time(time_s,time_e,userinput):
    time_delay = time_e - time_s
    time_R = round(time_delay,2)
    speed = len(userinput)/time_R
    return round(speed)

while True:
    ck= input(" ready to test :yes/no ")
    if ck == "yes":
     
     test =["In today's digital age, typing has become an essential skill for both personal and professional purposes. Whether you are a student, a job seeker, or an employee, having excellent typing skills can greatly enhance your productivity and efficiency","my name iS SOURAB . he is a goody man .and after your conversation",
      " this is a tree. and he is a protect for a summer season"]
     test1 = r.choice(test)
     print("    **** typing speed ****")
     print(test)
     print()
     print()
     time_1 = time()
     testinput = input(" Enter :")
     time_2 = time()

     print("Speed :", speed_time(time_1,time_2,testinput),"w/sec")
     print("Error :", mistake(test1,testinput))

    elif ck == " no":
        print("thank you ")
        break

    else:
        print(" wrong input")
 