expenses=[]
def add_expense():
    name = input("Enter name of the expense - ")
    amt = int(input("Enter the amount - "))
    category = input("Enter the category of the expense - ")
    expenses.append({"name":name,"amount":amt,"category":category})
    print("Expenses added successfully")
    
def view_expenses():
    if not expenses:
        print("Expenses record is empty")
    
    for exp in expenses:
      print(exp['name'], ":", exp['amount'], "(", exp['category'], ")") 
    
    print("All Done")

def total_expense():
    total = sum(e["amount"] for e in expenses)
    print ("Total spending : ",total)
    
while True:
    print ("List of choices :-")
    print("1. Adding Expense " ,"\n" ,"2. Veiwing Expense","\n","3. Total Expense","\n", "4. Exit")
    choice = input("Enter your choice : ")
    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expense()
    elif choice == "4":
        break
    else:
        print("Incorrect choice . Please choose again ")
    
    
    
    
