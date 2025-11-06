import pandas
import pandas as pd

# dataframe- is 2 dimensional dataframe, which store the data in row and coloumn with all type of datatype

# mydataset = {
#     'car' : ["BMW", "Volvo", "Ford"],
#     'passings' : [3, 7,2]
# }
# myvar = pandas.DataFrame(mydataset)
# print(myvar)
#
#
# employees = {
#     'id' : [101, 102, 103, 104, 105],
#     'Name' : ["John", "Cena", "scotts", "Moris", "Richier"],
#     'Department' : ["QA", "lead", "dev","BA", "DA"],
#     'Salary' : [10000, 50000, 20000, 35000, 12000]
# }

# var_emp = pandas.DataFrame(employees)
# print(var_emp)


# What is a Series?
# A Pandas Series is like a column in a table.
# It is a one-dimensional array holding data of any type.
# a = [1,7,2]
# myvar1 = pd.Series(a)
# print(myvar1)
#
# b = ["John", "Cena", "scotts", "Moris", "Richier", 12]
# myvarb = pd.Series(b)
# print(myvarb)


# #Labels:
# If nothing else is specified, the values are labeled with their index number. First value has index 0, second value has index 1 etc.
# This label can be used to access a specified value.
# print(myvarb[2])    #output through indexing


# What is a DataFrame?
# A Pandas DataFrame is a 2 dimensional data structure, like a 2 dimensional array, or a table with rows and columns.

data = {
  "calories": [420, 380, 390],
  "duration": [50, 40, 45]
}

df = pd.DataFrame(data)

print(df)


# series
data1 = [1,2,3,4,5]
var1 = pd.Series(data1)
print(var1)

# dataframe
data2 = {
    "calories" : [100, 200, 300],
    "houres"   : ["3hr", "2hrs", "2hrs"]
}

var2 = pd.DataFrame(data2)
print(var2)


seriesdata = [1,2,3,4,"mahesh"]
seriesvar = pd.Series(seriesdata)


dataframedata = {
    "car" : ["baleno","punch","safari"],
    "model" : ["2020","2021","2022"],
    "color" : ["black","white","yellow"]
}


dataframevar = pd.DataFrame(dataframedata)
print(dataframevar)