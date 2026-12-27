from functools import reduce

product = lambda No1,No2 : No1*No2

def main():
    Data = [2,3,2,9,7]
    print("List of the given data:",Data)
   

    RData = (reduce(product,Data))
    print("product  is:",RData)

if __name__ == "__main__":
    main()