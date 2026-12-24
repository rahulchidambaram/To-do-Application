# money = 50
# item = 15
# tax = 0.03

# total_cost = money - item - (item * tax)
# print(f"The total cost is {total_cost}")

# setence = "Hello, World! {}"
# print(setence.format(total_cost))

# week = 7
# days = int(input("How many days left for your birthday? "))
# rem_week = days // week
# print(f"There are {rem_week} weeks left for your birthday)")

# my_set = {1, 2, 3, 4, 5, 5 ,1}
# print(my_set)

# my_set.update([6, 10])
# print(my_set)

# zoo = ["lion", "tiger", "bear", "elephant", "giraffe"]

# zoo.pop(3)
# zoo.append("monkey")
# print(zoo)

# my_list = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
# i = 2
# while i < len(my_list):
#     i+=1
#     for day in my_list:
#         if day == "Monday":
#             print("-----")
#             continue
#         print(day)

#Dictionary

# my_vehicle = {
#     "model": "Ford",
#     "make": "Explorer",
#     "year": 2018,
#     "mileage": 40000
# }

# for x, y in my_vehicle.items():
#     print(f"{x}: {y}")

# vehicle2 = my_vehicle.copy()
# vehicle2['number_of_tires'] = 4
# vehicle2.pop('mileage')

# for x in vehicle2.keys():
#     print(f"The keys are: {x}")

#Functions
def name_function(fname, lname, age):
    #as a dictionary
    return {
        "first_name": fname,
        "last_name": lname,
        "age": age
    }

print(name_function("John", "Doe", 30))