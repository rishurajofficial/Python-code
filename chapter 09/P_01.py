f =open("poem.txt")

content = f.read()
if("twinkle" in content):
    print("twinkle is present in the content")
else:
    print("not present in content")    

f.close()    