

class Profile:
    def __init__(self,Firstname,Lastname,Likecount,friends):
        self.first=Firstname
        self.last=Lastname
        self.count=Likecount
        self.friends=friends
    def intro(self):
        print("Hello I am "+ self.first )

    def prof(self):
        print(f"Full name: {socmed.first} {socmed.last}")
        print(f"Likes: {socmed.count}")
        print("Friends")
        for friends in self.friends:
            print("  -",friends)
socmed=Profile("Yuan","Philip",2,["yuan","Philip","cortez"])
socmed.intro()
socmed.prof()


