
class Money:
    def __init__(self, firstname, lastname):
        self.first = firstname
        self.last = lastname
    def intro(self):
        print("Hello",self.first)
    def lastn(self):
        print("Lastname:",self.last)
# Creating an instance of the Money class
name = Money("Yuan", "Philip")
name.intro()
name.lastn()