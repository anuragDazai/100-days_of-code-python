import pandas 

weather = {
    "Days": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
    "Tempreature": [23, 26, 28, 22, 24, 25, 32]
}

data_frame = pandas.DataFrame(weather)
# print(data_frame)

# we can use dictionary looping in pandas same as noramal dictionary

# for (key, value) in weather.items():
#     print(key)
#     print(value)

# we can use pandas it's own looping iteration method

for (index, rows) in data_frame.iterrows(): # iterate through each rows and get the index and the row data
    # print(f"Index number: {index}")
    print(rows)
    if rows.Days == "Saturday":
        print(rows.Tempreature)

