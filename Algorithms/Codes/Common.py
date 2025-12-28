import random
import enum


class BashColouring(enum.Enum):
    # Reset
    Reset = "\033[0m"
    # Regular Colors
    Black = "\033[0;30m"
    Red = "\033[0;31m"
    Green = "\033[0;32m"
    Yellow = "\033[0;33m"
    Blue = "\033[0;34m"
    Purple = "\033[0;35m"
    Cyan = "\033[0;36m"
    White = "\033[0;37m"
    # Bold
    BoldBlack = "\033[1;30m"
    BoldRed = "\033[1;31m"
    BoldGreen = "\033[1;32m"
    BoldYellow = "\033[1;33m"
    BoldBlue = "\033[1;34m"
    BoldPurple = "\033[1;35m"
    BoldCyan = "\033[1;36m"
    BoldWhite = "\033[1;37m"
    # Underline
    UnderlineBlack = "\033[4;30m"
    UnderlineRed = "\033[4;31m"
    UnderlineGreen = "\033[4;32m"
    UnderlineYellow = "\033[4;33m"
    UnderlineBlue = "\033[4;34m"
    UnderlinePurple = "\033[4;35m"
    UnderlineCyan = "\033[4;36m"
    UnderlineWhite = "\033[4;37m"
    # Background
    BackgroundBlack = "\033[40m"
    BackgroundRed = "\033[41m"
    BackgroundGreen = "\033[42m"
    BackgroundYellow = "\033[43m"
    BackgroundBlue = "\033[44m"
    BackgroundPurple = "\033[45m"
    BackgroundCyan = "\033[46m"
    BackgroundWhite = "\033[47m"


effect = lambda Type: getattr(BashColouring, Type).value


def randomIntInList(listLength=5, biggestNumber=99):
    intList = []
    for index in range(listLength):
        intList.append(index)
    random.shuffle(intList)
    return intList
	
	#if listLength > biggestNumber: biggestNumber = listLength
	#intList = []
	#while listLength > len(intList):
	#    randomNumber = random.randint(1, biggestNumber)
	#    if randomNumber in intList: continue
	#    intList.append(randomNumber)
	#return intList


def unsortedListPrint(list):
    print(f"{effect('UnderlineWhite')}unsortedList:{effect('Reset')} {str(list[:10])} \
    {'...' if len(list) > 10 else ''}\n")


def sortedListPrint(sortType, time, list):
    print(f"{effect('UnderlineWhite')}{sortType}:{effect('Green')} {time}{effect('Reset')} \
    {str(list[:10])}{'...' if len(list) > 10 else ''}")