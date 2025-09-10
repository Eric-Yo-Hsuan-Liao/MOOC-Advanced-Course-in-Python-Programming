

class Person:
    def __init__(self, name: str, height: int):
        self.name = name
        self.height = height

    def __str__(self):
        return self.name

class Room:
    def __init__(self):
        self.people = []
        self.combined_height = 0
    
    def add(self, person: Person):
        self.people.append(person)
        self.combined_height += person.height
    
    def is_empty(self):
        if len(self.people) == 0:
            return True
        else:
            return False
    
    def print_contents(self):
        print(f'There are {len(self.people)} persons in the room, and their combined height is {self.combined_height} cm')
        for person in self.people:
            print(f'{person.name} ({person.height} cm)')
    
    def shortest(self):
        if len(self.people) == 0:
            return None
        else:
            shortest_height = 999
            for person in self.people:
                if person.height < shortest_height:
                    shortest_height = person.height
                    shortest_person = person.name
            return shortest_person
    
    def remove_shortest(self):
        shortest_person = self.shortest()
        for person in self.people:
            if person.name == shortest_person:
                removed = person
                self.people.remove(person)
                self.combined_height -= person.height
        return removed

room = Room()

room.add(Person("Lea", 183))
room.add(Person("Kenya", 172))
room.add(Person("Nina", 162))
room.add(Person("Ally", 166))
room.print_contents()

print()

removed = room.remove_shortest()
print(f"Removed from room: {removed.name}")

print()

room.print_contents()