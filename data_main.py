from data_package import cleaner
from data_package import analyzer

data = input("Enter a comma-separated list of numbers: ")
stringList = data.split(",")
stringList = cleaner.strip_whitespaces(stringList)

numList = []

try:
    for num in stringList:
        numList.append(float(num))

    numList = cleaner.remove_duplicates(numList)

    print("Cleaned and unique data:", numList)
    print("--------------------")

    print("Mean:", round(analyzer.calculate_mean(numList), 2))
    print("Maximum:", analyzer.find_maximum(numList))
    print("Minimum:", analyzer.find_minimum(numList))

except:
    print("Data Error: Please make sure you only enter numbers separated by commas.")