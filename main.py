#local file
from data import *

#Main Code
repeat = True

while repeat:
    print("1. Show BTC - Close Plot")
    print("2. Show BTC - Close Info")
    print("3. Show BTC - Open Info")
    print("4. Show BTC - High Info")
    print("5. Show BTC - Low Info")
    print("6. Show BTC - Volume Info")
    print("7. Show Data Frame Info")
    try:
        inputData = int(input("Please choose a number: "))
    except ValueError:
        print()
        print("Wrong Input Format")
        print()
        continue

    if inputData > 7 or inputData < 1:
        print()
        print("Wrong Command")
        print()
        continue

    print()
    print("-- Result -- ")
    print()
    match inputData:
        case 1:
            showPlot()
        case 2:
            showCloseInfo()
        case 3:
            showOpenInfo()
        case 4:
            showHighInfo()
        case 5:
            showLowInfo()
        case 6:
            showVolumeInfo()
        case 7:
            showDfInfo()


    print()
    print()

    print("Close the App? (1 | 2)")
    try:
        repeatInfo = int(input("1.Yes, 2.No : "))
    except ValueError:
        print()
        print("Wrong Input Format")
        print()
        continue


    if repeatInfo == 1:
        repeat = False
        print()
        print("Thanks to your attention. Goodbye!")
    else:
        print()
        print()
        print("-- Next Stage --")
        print()
        print()
