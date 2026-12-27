from functools import reduce

min = lambda No1,No2 :No2 if No1>No2 else No1

def main():
    Data = [0,-1,1,2,3,4,5,6,25,8,9]
    print("List of the given data:",Data)
   

    RData = (reduce(min,Data))
    print("Minimum Number is:",RData)

if __name__ == "__main__":
    main()