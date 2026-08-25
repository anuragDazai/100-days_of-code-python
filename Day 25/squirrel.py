import pandas

# data = pandas.read_csv("Day 25\\2018_squirrel_data.csv")
# fur_color = data["Primary Fur Color"]

class FurColor:
    def __init__(self):
        self.gray = 0
        self.Cinnamon = 0
        self.black = 0
        raw_data =  pandas.read_csv("Day 25\\2018_squirrel_data.csv")
        self.raw_data = raw_data["Primary Fur Color"]
        self.count()

    def count(self):
        for fur in  self.raw_data:
            print(fur)
            if fur == "Gray":
                self.gray += 1
            elif fur == "Cinnamon":
                self.Cinnamon += 1
            elif fur == "Black":
                self.black += 1
        self.save_data()

    def save_data(self):
        color_dic = { # in dictionary the keys are the rows we're creating and respective values of the key are the list of items corresponding to the key
            "Fur Color": ["Gray", "Cinnamon", "Black"],
            "Count": [self.gray, self.Cinnamon, self.black]
        }
        data = pandas.DataFrame(color_dic)
        data.to_csv("Day 25\\squirrel_colors.csv")
        
count = FurColor()

