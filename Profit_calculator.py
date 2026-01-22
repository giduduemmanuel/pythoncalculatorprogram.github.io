import sys
import pandas as pd

#create three lists
maize_list = []
beans_list = []
millet_list = []

def maize_function():
    #for maize
    #create a variables
    cost_price = float(input("What is the maize cost price? "))
    selling_price = float(input("What is the maize selling price? "))
    quantity_sold = float(input("What is the quantity sold? "))

    total_cost_price = cost_price*quantity_sold
    total_selling_price = selling_price*quantity_sold

    profit = total_selling_price-total_cost_price
    print("The total cost price = ", total_cost_price, " USD")
    print("The total selling price = ", total_selling_price, " USD")
    print("You earned a profit of = ", profit, " USD")

    #percentage
    percent_profit = (profit/total_cost_price)*100
    print("Your percentage profit = ", percent_profit, " %")

    if profit<=0:
        print("You did not make any profit today")
        print("This is not a profit, but a loss")
    else:
        print("You made a good profit today")
        
    #create csv file
    sales_data = {
        'cost_price':cost_price,
        'selling price':selling_price,
        'total cost price':total_cost_price,
        'total selling price':total_selling_price,
        'profit':profit,
        'percentage profit':percent_profit
    }
    
    maize_list.append(sales_data)
    df = pd.DataFrame(maize_list)
    df.to_csv("Maize_data.csv",index=False)
    

def beans_function():
    #for beans
    #create a variables
    cost_price = float(input("What is the beans cost price? "))
    selling_price = float(input("What is the beans selling price? "))
    quantity_sold = float(input("What is the quantity sold? "))

    total_cost_price = cost_price*quantity_sold
    total_selling_price = selling_price*quantity_sold

    profit = total_selling_price-total_cost_price
    print("The total cost price = ", total_cost_price, " USD")
    print("The total selling price = ", total_selling_price, " USD")
    print("You earned a profit of = ", profit, " USD")

    #percentage
    percent_profit = (profit/total_cost_price)*100
    print("Your percentage profit = ", percent_profit, " %")

    if profit<=0:
        print("You did not make any profit today")
        print("This is not a profit, but a loss")
    else:
        print("You made a good profit today")
        
    #create csv file
    sales_data = {
        'cost_price':cost_price,
        'selling price':selling_price,
        'total cost price':total_cost_price,
        'total selling price':total_selling_price,
        'profit':profit,
        'percentage profit':percent_profit
    }
    
    beans_list.append(sales_data)
    df = pd.DataFrame(beans_list)
    df.to_csv("Beans_data.csv",index=False)

def millet_function():
    #for millet
    #create a variables
    cost_price = float(input("What is the millet cost price? "))
    selling_price = float(input("What is the millet selling price? "))
    quantity_sold = float(input("What is the quantity sold? "))

    total_cost_price = cost_price*quantity_sold
    total_selling_price = selling_price*quantity_sold

    profit = total_selling_price-total_cost_price
    print("The total cost price = ", total_cost_price, " USD")
    print("The total selling price = ", total_selling_price, " USD")
    print("You earned a profit of = ", profit, " USD")

    #percentage
    percent_profit = (profit/total_cost_price)*100
    print("Your percentage profit = ", percent_profit, " %")

    if profit<=0:
        print("You did not make any profit today")
        print("This is not a profit, but a loss")
    else:
        print("You made a good profit today")
        
    #create csv file
    sales_data = {
        'cost_price':cost_price,
        'selling price':selling_price,
        'total cost price':total_cost_price,
        'total selling price':total_selling_price,
        'profit':profit,
        'percentage profit':percent_profit
    }
    
    millet_list.append(sales_data)
    df = pd.DataFrame(millet_list)
    df.to_csv("Millet_data.csv",index=False)

def main_function():
    print("="*10,"Welcome to the Profit Calculator program","="*10)
    #create menu
    print("1. Maize\n2.Beans.\n3.Millet")
    user_choice=int(input("Please select an item from the list above: "))
    
    #check the user choice
    if user_choice==1:
        maize_function()
        
    elif user_choice==2:
        beans_function()
        
    elif user_choice ==3:
        millet_function()
    else:
        print("You did not enter a valid input! ")
    

#use the while to run arounf the program
while True:
    main_function()
    print("Do you want to proceed with the program: Choose from the list below:")
    user_input = int(input("1. Continue \n2.Exit: \n"))
     
    match(user_input):
        case 1:
            print("You are continuing")
            main_function()
        case 2:
            print("You have selected to quit")
            sys.exit()
        case _:
            print("You entered an invalid option")