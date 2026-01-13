

class Ravikiran:
    
    def friendship(self):
        print("Ravikiran is my friend")

class Gobiraj:
    
    def __init__(self, ravikiran):
        self.humanref = ravikiran
        print("Gobiraj is my friend")
        self.humanref.friendship()
        

smartboy=Ravikiran()
salemfriend=Gobiraj(smartboy)


# aggreagation example

class Ravikiran:
    def friendship(self):
        print("Ravikiran is my friend")

class Gobiraj:
    def __init__(self):
        self.friend = None   # No ownership

    def add_friend(self, friend):
        self.friend = friend

    def introduce(self):
        print("Gobiraj is my friend")
        self.friend.friendship()


# Ravikiran exists independently
smartboy = Ravikiran()

# Gobiraj exists independently
salemfriend = Gobiraj()

# Aggregation happens here
salemfriend.add_friend(smartboy)

salemfriend.introduce()
