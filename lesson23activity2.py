lno = int(input("Enter the larger number"))
sno = int(input("Enter the smaller number"))
while(sno):
    nstore = sno
    sno = lno%sno
    lno = nstore
print("HCF = ",lno)