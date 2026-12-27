from functools import reduce

max = lambda No1,No2 :No1 if No1>No2 else No2

def main():
    Data = [1,2,3,4,5,6,25,8,9]
    print("List of the given data:",Data)
   

    RData = (reduce(max,Data))
    print("Max Number is:",RData)

if __name__ == "__main__":
    main()