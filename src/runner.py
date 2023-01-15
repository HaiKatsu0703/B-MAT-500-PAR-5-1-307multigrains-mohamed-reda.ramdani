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
    def put_to_list(self, *args):
        lst = []
        for i in range (len(args)):
            lst.append((args[i]))
        return lst
        

    def display_ressources(self):
        self.ressources = self.list_args[:4]
        print("Resources: ", end="")
        for i in range(len(self.ressources)):
            if i == len(self.ressources) - 1:
                print(str(self.ressources[-1]) + " F" + str(i + 1))
                break
            print(str(self.ressources[i]) + " F" + str(i + 1) + ", ", end="")
        print("")
    
    def update_coordonates(self, matrix, posx, posy, maximum, curr_pos):
        if matrix[curr_pos][len(matrix[curr_pos]) - 1]:
            if matrix[curr_pos][posx] > 0 and maximum > matrix[curr_pos][len(matrix[curr_pos]) - 1] / matrix[curr_pos][posx] > 0:
                posy = curr_pos
                maximum = matrix[curr_pos][len(matrix[curr_pos]) - 1] / matrix[curr_pos][posx]
        elif maximum > matrix[curr_pos][posx] > 0:
            posy = curr_pos
            maximum = matrix[curr_pos][len(matrix[curr_pos]) - 1] / matrix[curr_pos][posx]
        return posx, posy, maximum
        
    def find_matrix_coordonates(self, matrix):
        maximum = 7777777777777777
        posx = -10000
        posy = -10000
        prices = []

        for i in range(0, 5):
            prices.append(matrix[4][i])
        minimum = min(prices)
        if minimum >= 0:
            return -1, -1
        else:
            posx = prices.index(minimum)
        for i in range(0, 4):
           posx, posy, maximum = self.update_coordonates(matrix, posx, posy, maximum, i)
        return posx, posy
    
    def update_matrix_with_units(self, matrix, posX, posY):
        new_matrix_y = []
        for i in range (len(matrix[posY])):
            new_matrix_y.append(matrix[posY][i] / matrix[posY][posX])
        matrix[posY] = new_matrix_y
        for i in range(0, 5):
            tmp = matrix[i][posX]
            if i == posY:
                continue
            for j in range(0, 10):
                matrix[i][j] -= tmp * matrix[posY][j]

    def get_unit_number(self):
        matrix = []
        matrix.append(self.put_to_list(1.0, 0.0, 1.0, 0.0, 2.0, 1.0, 0.0, 0.0, 0.0, float(self.list_args[0])))
        matrix.append(self.put_to_list(1.0, 2.0, 0.0, 1.0, 0.0, 0.0, 1.0, 0.0, 0.0, float(self.list_args[1])))
        matrix.append(self.put_to_list(2.0, 1.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0, 0.0, float(self.list_args[2])))
        matrix.append(self.put_to_list(0.0, 0.0, 3.0, 1.0, 2.0, 0.0, 0.0, 0.0, 1.0, float(self.list_args[3])))
        matrix.append(self.put_to_list(-float(self.list_args[4]), -float(self.list_args[5]), -float(self.list_args[6]), -float(self.list_args[7]), -float(self.list_args[8]), 0.0, 0.0, 0.0, 0.0, 0.0))
        
        units = self.put_to_list(-1,-1,-1,-1)
        while 1:
            posX, posY = self.find_matrix_coordonates(matrix)
            if posX == -1 or posY == -1:
                break
            self.update_matrix_with_units(matrix, posX, posY)
            units[posY] = posX
        nb_units = [0, 0, 0, 0, 0]
        for i in range(0, 4):
            if units[i] != -1 and matrix[i][-1] != 0:
                nb_units[units[i]] = "{:.2f}".format(matrix[i][-1])
        self.unit_number = nb_units  
        return (
            self.unit_number
        )

    def display_unit(self):
        #print()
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
                    + str(self.unit_number[i])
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
