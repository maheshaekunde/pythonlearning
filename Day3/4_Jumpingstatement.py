# break:
# when i is 5 break the loop:
# for i in range(1,20):
#     if i==5:
#         break
#     print(i)        #it will exit before 5(1,2,3,4)
# print("Exited!!")

# when i is 5 skip the 5:
# for i in range(1,11):
#     if i==5:
#         continue
#     print(i)  (1,2,3,4,6,7,8,...)

# when i is 3,5,7 skip
for i in range(1,11):
    if i==3 or 5 or 7:
        continue
print("done!!")