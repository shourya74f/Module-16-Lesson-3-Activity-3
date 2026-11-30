print("XOR all pairs cancel")
print("[1, 4, 3, 3] XOR of all: ", 1^4^3^3, "Binary: ", bin(1^4^3^3)[2:])
print("Split bit 1 -> Group A(bit 0 ON): 1, Group B(bit 0 OFF): 4")

n=int(input("Enter a number: "))
g=input("Is bit 0 of "+str(n)+" ON?")
print("Check the split bit.")
if n&1:
    print(" ", n, " binary: ", bin(n)[2:], "bit 0 ON - Group A your guess ", g)
else:
    print(" ", n, " binary: " ,bin(n)[2:], "bit 0 OFF - Group B your guess ", g)