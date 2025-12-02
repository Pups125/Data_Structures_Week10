class Person:
    def __init__(self, name):
        self.name = name
        self.friends = []
    
    def add_friend(self, other_people):
        if other_people not in self.friends:
            self.friends.append(other_people)

john = Person("john")
mary = Person("mary")

print(john.name)
john.add_friend(mary)
print(john.friends[0].name)
    

class SocialNetwork:
    def __init__(self):
        self.Persons = {}

    def add_person(self, name):
        if name not in self.Persons:
            self.Persons[name] = Person(name)

    def add_friendship(self, person1_name, person2_name):
        if person1_name in self.Persons and person2_name in self.Persons:
            person1 = self.Persons[person1_name]
            person2 = self.Persons[person2_name]

            person1.add_friend(person2)
            person2.add_friend(person1)
        else:
            print(f"Error: One or both people dont exist")

    def print_network(self):
        for person_name, person_obj in self.Persons.items():
            friend_names = [c.name for c in person_obj.friends]
            connected_people = ", ".join(friend_names)
            print(f"{person_name} is friends with {connected_people}")
    

network = SocialNetwork()
network.add_person("john") 
network.add_person("mary") 
network.add_person("Dan") 
network.add_friendship("john", "mary") 
network.add_friendship("john", "Dan") 

network.print_network()