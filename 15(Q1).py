square =lambda No1:No1**2

def main():
    Data =[2,3,4,5,6,7]

    MData =list(map(square,Data))
    print("Square of the numbers in the list:",MData)

if __name__ == "__main__":
    main()