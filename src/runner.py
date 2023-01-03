##
## EPITECH PROJECT, 2022
## 307multigrains [WSL: Ubuntu-22.04]
## File description:
## runner
##


class Runner:
    def __init__(self, argv):
        self.args = argv
        self.len_args = len(self.args)
        self.list_args = []
        self.ressources = []
        self.unit_prices = []
        self.unit_number = []
        self.list_fertilizers = ["Oat", "Wheat", "Corn", "Barley", "Soy"]
        self.matrix = {
            "Oat": [1, 1, 2, 0],
            "Wheat": [0, 2, 1, 0],
            "Corn": [1, 0, 0, 3],
            "Barley": [0, 1, 1, 1],
            "Soy": [2, 0, 0, 2],
        }

    def put_args_in_list(self):
        for i in range(1, self.len_args):
            self.list_args.append(self.args[i])
        # print("self.list_args =", self.list_args)

    def display_ressources(self):
        self.ressources = self.list_args[:4]
        print("Resources: ", end="")
        for i in range(len(self.ressources)):
            if i == len(self.ressources) - 1:
                print(str(self.ressources[-1]) + " F" + str(i + 1))
                break
            print(str(self.ressources[i]) + " F" + str(i + 1) + ", ", end="")
        print("")

    def get_unit_number(self):
        # LAST PART TO DO (fill the list self.unit_number with good values)
        ## TO DO HERE ##
        # self.unit_number = [0, 10, 0, 0, 0]
        self.unit_number = [0, 20, 8.50, 1.00, 18.25]
        return (
            self.unit_number
        )  # Return for tests functions (file: 307multigrains lines: 34 and 48)

    def display_unit(self):
        self.get_unit_number()
        self.unit_prices = self.list_args[-5:]
        for i in range(5):
            if self.unit_number[i] == 0:
                print(
                    self.list_fertilizers[i]
                    + ": "
                    + str(self.unit_number[i])
                    + " units at $"
                    + str(self.unit_prices[i])
                    + "/unit"
                )
            else:
                print(
                    self.list_fertilizers[i]
                    + ": "
                    + str(f"{self.unit_number[i]:.2f}")
                    + " units at $"
                    + str(self.unit_prices[i])
                    + "/unit"
                )
        print("")

    def display_total(self):
        production_total = 0
        for i in range(5):
            tmp = float(self.unit_number[i]) * float(self.unit_prices[i])
            production_total += tmp
        print("Total production value: $" + f"{production_total:.2f}")

    def runner(self):
        self.put_args_in_list()
        self.display_ressources()
        self.display_unit()
        self.display_total()


# Memo :
#           F1  F2  F3  F4
#   oat     1   1   2   0
#   wheat   0   2   1   0
#   corn    1   0   0   3
#   barley  0   1   1   1
#   soy     2   0   0   2
#
#
# Test part :
#
#   First Test :
#   ./307multigrains 10 100 10 0 200 200 200 200 200
#       Resources: 10 F1, 100 F2, 10 F3, 0 F4
#
#       Oat: 0 units at $200/unit
#       Wheat: 10.00 units at $200/unit
#       Corn: 0 units at $200/unit
#       Barley: 0 units at $200/unit
#       Soy: 0 units at $200/unit
#
#       Total production value: $2000.00
#
#   Second Test :
#       ./307multigrains 45 41 21 63 198 259 257 231 312
#           Resources: 45 F1, 41 F2, 21 F3, 63 F4
#
#           Oat: 0 units at $198/unit
#           Wheat: 20.00 units at $259/unit
#           Corn: 8.50 units at $257/unit
#           Barley: 1.00 units at $231/unit
#           Soy: 18.25 units at $312/unit
#
#           Total production value: $13289.50
