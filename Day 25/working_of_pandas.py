import pandas

data = pandas.read_csv("Day 25/weather_data.csv")
# list_data = data.to_dict()
# data_list = data["temp"].to_list() # list can be only created if we've access to the column of that perticular dataset, and dict returns the dictionary object which contains all the column of that particular dataset

# # 
# print(data_list)

# # def average(list_of_numbers):
# #     # sum = 0
# #     return sum(list_of_numbers) /  len(list_of_numbers)


# # print(average(data_list))

# # using pandas to do the same.
# print(data["temp"].mean()) # we always have to tap into the whole object that we get from reding the csv file.
# print(data["temp"].max())

# # we can directly accesss the colum as if it's a method itself
# print(data.condition)

print(data.day == "Monday")
print(data[data["day"] == "Monday"])


day, condition = data[data.day == "Monday"].day, data[data.day == "Monday"].condition
print(day, condition)
# temp = day.temp
# F = (day * 9/5) + 32
# print(F)


# print(data[data.temp == data.temp.max()])


# creating a dataframe from scratch by using the pandas library.

# data_dict = {"student": ["Aakash", "Gautam"], 
#             "age" : [18,20],
#             "sex" : ["Male","Female"]}

# data = pandas.DataFrame(data_dict)
# data.to_csv("new_dataframe.csv")
