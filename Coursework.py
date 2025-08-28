'''
In the first part of the code I have created a class and an instance (sn), then I test the block of code
just in case that there is not any error (method getdata), after, if the input is correct, read the file and
separate and split each line and I keep the value into the variable x as a list.
'''

class Openfile:
    def __init__(self, __filename):
        self.__filename = __filename
        self.data = ""

    def getdata(self):

        try:
            with open(self.__filename, "r") as file:
                self.data = file.read()

        except FileNotFoundError:
            print("File not found. Please enter a new file name.")

    def print_data(self):
        print(self.data)

file_name = input("Enter a file name: ")
sn: Openfile = Openfile(file_name)
sn.getdata()
sn.print_data()

friends_dict = {}

with open("nw_data3.txt", "rt") as f:
    nr = int(f.readline())
    for line in f:
        data = line.split()
        for x in data:
            friends_dict[x] = []

    print('===============================================')

    f.seek(1) #Change the position of the File Handle, which defines from where the data has to be read or written#
    next(f) #return the next item in a iterator#

    for line in f:
        data = line.split()
        if len(data) > 1:
            for x in data:
                if data[0] is x:
                    friends_dict.setdefault(data[0], []).append(data[1])
                elif data[1] is x:
                    friends_dict.setdefault(data[1], []).append(data[0])
                else:
                    print('Error')



'''
To display the Social Network, I created a class (Social Network), I defined the constructor and two variables, 
after that, I use display_social_network like a method to display pretty the social network, in which I call friends_dict
and I add -> between them. Also, I did another two methods, display_friend_user, which you use the index to call a user and
print the name of the friends of the user that you are calling at. The last method, it is count_number_of_friends to print
the number of friends that a user has. 
'''
class SocialNetwork:
    def __init__(self, __user_name, user_friends):
        self.__user_name = __user_name
        self.user_friends = user_friends

    def display_social_network(self):
        for user in range(self):
            __user_name = list(friends_dict)[user]
            user_friends = ', '.join(list(friends_dict.values())[user])
            print(__user_name + ' -> ' + user_friends)


    def display_friends_user(self):
        __user_name = list(friends_dict)[self]
        user_friends = ', '.join(list(friends_dict.values())[self])
        print(__user_name + ' -> ' + user_friends)


    def count_number_of_friends(self):
        __user_name = list(friends_dict)[self]
        user_friends = list(friends_dict.values())[self]
        print('User ' + __user_name + ' have ' + str(len(user_friends)) + ' friends.')

'''
I created a child class named Connections with Social Network like her parent class, I add a new variable named 
user_set, inside that class, I did three methods, the first one, it is recommend_friends, I use a loop FOR to add a 
friend if the element is not in user_friends values. After, to print it, I use an if and else. The next method that I 
used it is friends_of_the_friends in which I am looking for two users which have a friend in common. The last method, 
it is the one I want to know which user has less friends or no friends.
'''
class Connections (SocialNetwork):
    def __init__(self, __user_name, user_friends, user_set):
        super().__init__(self, __user_name, user_friends)
        self.user_set = user_set

    def recommend_friends(self):
        __user_name = list(friends_dict)[self]
        user_friends = list(friends_dict.values())[self]
        user_set = set()
        for friends in user_friends:
            friends_of_friends = friends_dict[str(friends)]

            for element in friends_of_friends:
                if element not in user_friends and element != __user_name: #!= not equal to operator#
                    user_set.add(element)

        if len(user_set) != 0:
            print('The recommended friend for ' + __user_name + ' is ' + ','.join(user_set))
        else:
            print('The recommended friend for ' + __user_name + ' is none.')

    def friends_of_the_friends(self):
        __user_name = list(friends_dict)[self]
        user_friends = list(friends_dict.values())[self]
        user_set = set()
        for friend in user_friends:
            friends_of_friends = friends_dict[str(friend)]
            for element in friends_of_friends:
                if element != __user_name:
                    user_set.add(element)
            if len(user_set) == 0:
                print(str(friend) + ' -> none')
            else:
                print(str(friend) + ' -> ' + ', '.join(user_set))
            user_set.clear()

    def least_friends(self):
        number_of_friends = {}
        for user in range(self):
            __user_name = list(friends_dict)[user]
            user_friends = list(friends_dict.values())[user]
            number_of_friends[__user_name] = len(user_friends)
        print(number_of_friends)
        print('===============================================')
        min_value = min(number_of_friends.values())
        if min_value == 0:
            keys = [k for k, v in number_of_friends.items() if v == min_value]
            print('The user with no friends is: ' + ', '.join(keys))
            print('===============================================')
            for j in keys:
                number_of_friends.pop(j)
            min_value = min(number_of_friends.values())
            keys = [k for k, v in number_of_friends.items() if v == min_value]
            print('The user who has least friends is: ' + ', '.join(keys))
        else:
            keys = [k for k, v in number_of_friends.items() if v == min_value]
            print('The user who has least friends is: ' + ', '.join(keys))


print('===============================================')
SocialNetwork.display_social_network(14)
print('===============================================')
SocialNetwork.display_friends_user(4)
print('===============================================')
SocialNetwork.count_number_of_friends(3)
print('===============================================')
Connections.recommend_friends(2)
print('===============================================')
Connections.friends_of_the_friends(1)
print('===============================================')
Connections.least_friends(14)
print('===============================================')