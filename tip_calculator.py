print("Welcome \nBill tip calculator")
#user inputs
bill_total= float(input("Enter the invoice amount :$"))
tip_chosen = int(input("please choose a tip% : 10% 12% or 15% :%"))
split_bill = int(input("How many people to be split the bill :"))
#calucaltion
tip_amount = (tip_chosen/100)*bill_total
bill_per_person = (bill_total + tip_amount)/split_bill
print(round(bill_per_person,2))
