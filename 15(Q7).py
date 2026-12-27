length= lambda No : True if len(No)>5 else False 

def main():
    Data = ["Aditi","Mayur","Ganesh","Piyush","Marvellous" ]
    print("List of the given data:",Data)
   

    FData = list(filter(length,Data))
    print("Strings having length greater than five:",FData)

if __name__ == "__main__":
    main()