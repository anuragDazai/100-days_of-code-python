# attributes are the things that the object has more like properties
# methods are the things that the object can do more like capabilities

class user: 
    def __init__(self, userID, userName):

        self.userID = userID
        self.userName = userName
        self.followers = 0  # default value for followers, starts at 0 unless changed later
        self.following = 0  # default value for following, starts at 0 unless changed later

    def follow(self, user_to_follow):
        self.following += 1  # increment following count
        user_to_follow.followers += 1  # increment followers count of the user being followed   


user1 = user(1, "John Doe")  # creating a user object with ID and name
user2 = user(2, "Jane Smith")  # creating another user object with ID and name

user1.follow(user2)  # user1 follows user2 here self means user1 object and user_to_follow means user2 object it is passed as an argument to the follow method
print(user1.following)  # prints 1, user1 is following one user, following is an attribute of the user class
print(user2.followers)  # prints 1, user2 has one follower (user1)
        