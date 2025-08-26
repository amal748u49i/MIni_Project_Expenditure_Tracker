from datetime import datetime

file=open("new.txt","r")
data=file.read().splitlines()
expense={}
for i in data:
    final=i.split(",")
    if final[0] not in expense:
        expense[final[0]]=[{"time":final[1],"category":final[2],"amount":int(final[3])}]
    else:
        expense[final[0]].append({"time":final[1],"category":final[2],"amount":int(final[3])})
def add_expense():
    global expense
    now = datetime.now()
    date_str = now.strftime("%Y-%m-%d")
    time_str = now.strftime("%H:%M:%S")
    category = input("Enter the category of expense::")
    amount = input("Enter the amount of expense::")
    expense_entry = {
        "time": time_str,
        "category": category,
        "amount": amount
    }
    if date_str in expense:
        expense[date_str].append(expense_entry)
    else:
        expense[date_str]=[expense_entry]
    print("Expense added!")
    f=open("new.txt","w")
    for i in expense:
        for j in expense[i]:
            f.write(f"{i},{j["time"]},{j["category"]},{j["amount"]}\n")

    f.close()

def view_expenseofspecific_date():
    total_expense = 0
    expense_date = input("Enter the date you want to see the expenses (yyyy-mm-dd)::")
    if expense_date not in expense:
        print("No expense detected.")
    else:
        print(f"\nDate: {expense_date}")
        print("--------------")
        for i in expense[expense_date]:
            print(f"Time | {i['time']} -------> Category | {i["category"].capitalize()} - Amount={i['amount']}")
            total_expense += int(i["amount"])
        print("--------------")
        print(f"Total expense for the day ({expense_date}) = {total_expense}")

def view_all():
    total_expense = 0
    for i in expense:
        total=0
        print(f"\nDate: {i}")
        print("--------------")
        for j in expense[i]:
            print(f" Time | {j['time']} -------> Category | {j['category'].capitalize()} - Amount={j['amount']}")
            total_expense += int(j['amount'])
            total+=int(j["amount"])
        print("--------------")
        print(f"Total sum of expense for {i} = {total}\n")
    print(f"Total sum of expenses = {total_expense}")

def view_bycategory():
    total = 0
    category_tocheck = input("Enter the category of expense you want to see::").lower()
    count = 1
    print(f"\nCategory: {category_tocheck}")
    for i in expense:
        for j in expense[i]:
            if j["category"].lower() == category_tocheck:
                print(f"{count}. Date--{i} | Time--{j['time']} | amount={j['amount']}")
                total += int(j['amount'])
                count += 1
    print(f"Total expense spent in {category_tocheck.capitalize()} = {total}")

def summary_cat():
    print(f"\nCategory Summary.")
    total=0
    for i in expense:
        for j in expense[i]:
            print(f"{j["category"].capitalize()}--{j["amount"]}")
            total+=j["amount"]
    print(f"The total amount spent={total}")

def delete():
    what=input("expense on what date u want to delete?::")
    for i in expense:
        if i==what:
            cat=input("what category u want to delete?")
            for j in expense[i]:
                if j["category"].lower()==cat.lower():
                    expense[i].remove(j)
    else:
        print("No expense added for this data...")
    save()
    
def summary_date():
    print("\nSummary by date.")
    for i in expense:
        date_total=0
        for j in expense[i]:
            date_total+=int(j["amount"])
        print(f"{i} -----> Total expense of the day is {date_total}")
def month_vise_or_year_vise():
    what=input("Enter what you want to see-month vise or year vise:(month/year):").strip().lower()
    if what=="month":
        months = {
        "january": "01",
        "february": "02",
        "march": "03",
        "april": "04",
        "may": "05",
        "june": "06",
        "july": "07",
        "august": "08",
        "september": "09",
        "october": "10",
        "november": "11",
        "december": "12"
        }
        mon=input("Enter the month::").lower()
        if mon in months:
            total_expense=0
            print("\nMonth wise.")
            print("---------")
            for i in expense:
                check=i.split("-")
                if months[mon]==check[1]:
                    for j in expense[i]:
                        total_expense+=int(j["amount"])
                        print(f"{j['category']}--{j['amount']}")
            print("----------")
            print(f"Total expense for {mon.capitalize()} is {total_expense}")
        else:
            print("Enter a valid month please!!!!")
    elif what=="year":
        year=input("Enter the year::")
        total=0
        print("\nYear wise")
        print("---------")
        for i in expense:
            check=i.split("-")
            if check[0]==year:
                for j in expense[i]:
                    total+=j['amount']
                    print(f"{j["category"]}--{j["amount"]}")
        print("---------")
        print(f"Total expense for the year {year} is {total}")
    else:
        print("not valid")

def save():
    f=open("new.txt","w")
    for i in expense:
        for j in expense[i]:
            f.write(f"{i},{j["time"]},{j["category"]},{j["amount"]}\n")
    f.close()
while True:
    print("\n1. Add Expense")
    print("2. View All Expenses")
    print("3. View by specific date")
    print("4. View by specific category")
    print("5. View summary by date")
    print("6. View expense by month/year")
    print("7. View summary by category")
    print("8. Delete an expense")
    print("9. Save and Exit")

    choice = input("Enter your choice (number):: ")
    if choice == "1":
        add_expense()
    elif choice == "2":
        view_all()
    elif choice == "3":
        view_expenseofspecific_date()
    elif choice == "4":
        view_bycategory()
    elif choice == "5":
        summary_date()
    elif choice == "6":
        month_vise_or_year_vise()
    elif choice == "7":
        summary_cat()
    elif choice == "9":
        save()
        break
    elif choice == "8":
        delete()
    else:
        print("enter a valid number:::")