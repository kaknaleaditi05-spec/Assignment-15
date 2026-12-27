from functools import reduce
sum = lambda No1,No2 :No1+No2

def main():
    Data = [1,2,3,4,5,6,7,8,9]
    print("List of the given data:",Data)
   

    RData = (reduce(sum,Data))
    print("Addition is:",RData)

if __name__ == "__main__":
    main()