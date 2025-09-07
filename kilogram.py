mass=int(input("Enter object's mass: "))
weight=mass * 9.8
print("The weigh is:",weight)

if weight > 500:
    print("It is too heavy")
elif weight<100:
    print("It is too light")