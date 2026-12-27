div= lambda No: No %3 ==0 and No% 5 == 0

def main():
    Data = [2,4,15,10,9,12 ]
    print("List of the given data:",Data)
   

    FData = list(filter(div,Data))
    print("Numbers divisible by both 3 and 5",FData)

if __name__ == "__main__":
    main()