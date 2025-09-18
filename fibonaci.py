input = int(input("Masukkan angka fibonaci : "))

temp1 = 1
temp2 = 1
result = 0
for i in range(1, input + 1):
    if i < 3:
        print(1)
    else:
        result = temp1+temp2
        
        temp1 = temp2
        temp2 = result

        print(result)