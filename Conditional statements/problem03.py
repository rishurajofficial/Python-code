s1=int(input("enter the marks of subject 1: "))
s2=int(input("enter the marks of subject 2: "))
s3=int(input("enter the marks of subject 3: "))


total_percentage = (100*(s1+s2+s3))/300

if(total_percentage>=40 and s1>33 and s2>33 and s3>33):
    print("you are passed",total_percentage)

else:
    print("you failed",total_percentage)    


