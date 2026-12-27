
countEven= lambda No: No % 2 ==0


def main():
    Data = [2,3,2,5,9,7,0,12,20,16]
    print("List of the given data:",Data)

    FData = (list(filter(countEven,Data)))
    print("Data after Filter:",FData)

    print(len(FData))

if __name__ == "__main__":
    main()