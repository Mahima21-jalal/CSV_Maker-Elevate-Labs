import pandas as pd
import matplotlib.pyplot as plt

df = None

def create_auto_csv():
    global df
    data = {
        "Product": ["Laptop", "Phone", "Tablet", "Laptop", "Phone", "Tablet", "Phone", "Laptop"],
        "Sales": [55000, 30000, 20000, 62000, 29000, 25000, 32000, 72000]
    }
    df = pd.DataFrame(data)
    df.to_csv("sales.csv", index=False)
    print("\n✔ CSV Generated Automatically (sales.csv)\n")
    print(df)

def enter_custom_data():
    global df
    rows = int(input("\n👉 How many rows do you want to enter?: "))
    data = {"Product": [], "Sales": []}

    for i in range(rows):
        p = input(f"Enter product name for row {i+1}: ")
        s = int(input(f"Enter sales for {p}: "))
        data["Product"].append(p)
        data["Sales"].append(s)

    df = pd.DataFrame(data)
    df.to_csv("sales.csv", index=False)
    print("\n✔ Custom Data Saved to CSV (sales.csv)\n")
    print(df)

def show_summary():
    global df
    if df is None:
        print("\n⚠ Please load or create data first.\n")
        return
    print("\n📊 Data Summary:\n")
    print(df.describe())
    print("\n💰 Total Sales:", df['Sales'].sum())

def analyze_by_product():
    global df
    if df is None:
        print("\n⚠ Please load or create data first.\n")
        return

    grouped = df.groupby("Product")["Sales"].sum()
    print("\n📍Sales by Product:\n", grouped)

    choice = input("\n📈 View graph? (y/n): ")
    if choice.lower() == "y":
        grouped.plot(kind="bar")
        plt.title("Sales by Product")
        plt.xlabel("Product")
        plt.ylabel("Sales")
        plt.show()

def show_menu():
    while True:
        print("\n==== 📌 Data Analysis System =====")
        print("1️⃣ Generate Auto CSV")
        print("2️⃣ Enter Custom Data")
        print("3️⃣ Show Summary Stats")
        print("4️⃣ Analyze & Graph by Product")
        print("5️⃣ Exit")
        
        choice = input("\n👉 Enter your choice: ")

        if choice == "1":
            create_auto_csv()
        elif choice == "2":
            enter_custom_data()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            analyze_by_product()
        elif choice == "5":
            print("\n🚪 Exiting... Thank you 😊")
            break
        else:
            print("\n❌ Invalid choice! Try again.\n")

# Run Program
show_menu()
