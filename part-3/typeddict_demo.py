from typing import TypedDict

class Person(TypedDict):

    name: str
    age: int

new_person: Person = {'name':'rifat', 'age':'27'}

print(new_person)