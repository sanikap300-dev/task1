n = int(input("enter rows:"))
open("task3.txt","w").write(" ")

for i in range(n):
    txt="#####"
    print(txt)
    open("task3.txt","a").write(txt + "/n")