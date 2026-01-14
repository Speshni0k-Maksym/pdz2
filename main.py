import pandas as pd
import random

class Person:
    cities = ["Kyiv", "Lviv", "Odessa", "Kharkiv", "Dnipro", "Zaporizhzhia", "Vinnytsia", "Zhytomyr"]
    
    def __init__(self, first_name, last_name, age, phone, city=None):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.phone = phone
        self.city = city if city else self.generate_city()
    
    def generate_city(self):
        return random.choice(self.cities)
    
    def display_fields(self):
        print(f"First Name: {self.first_name}")
        print(f"Last Name: {self.last_name}")
        print(f"Age: {self.age}")
        print(f"City: {self.city}")
        print(f"Phone: {self.phone}")
        print("-" * 30)

def write_to_csv(objects_list, filename="people.csv"):
    data = []
    for person in objects_list:
        data.append({
            "First Name": person.first_name,
            "Last Name": person.last_name,
            "Age": person.age,
            "City": person.city,
            "Phone": person.phone
        })
    
    df = pd.DataFrame(data)
    df.to_csv(filename, index=False, encoding='utf-8-sig')
    print(f"Data written to {filename}")
    return df

people = [
    Person("Ivan", "Petrenko", 25, "+380501234567"),
    Person("Maria", "Ivanenko", 30, "+380671234568", "Lviv"),
    Person("Oleksiy", "Sydorenko", 22, "+380931234569"),
    Person("Anna", "Kovalenko", 28, "+380631234570"),
]
    
print("People information:")
for person in people:
    person.display_fields()

df = write_to_csv(people)
    
print("\nData from DataFrame:")
print(df)
    
print("\nAge statistics:")
print(df["Age"].describe())
    
print("\nPeople count by city:")
print(df["City"].value_counts())