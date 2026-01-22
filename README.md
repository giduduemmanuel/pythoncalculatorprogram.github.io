# pythoncalculatorprogram.github.io
Profit Calculator is a Python command-line application that calculates profit and percentage profit for maize, beans, and millet sales, and stores transaction records in CSV files using Pandas.

📊 Profit Calculator (Python CLI Application)
This project is a Python command-line profit calculator designed to help users calculate profit, loss, and percentage profit for agricultural produce such as maize, beans, and millet.
The program also stores sales records in CSV files for future reference using the Pandas library.
This project is ideal for:
    • Python beginners
    • Students learning file handling and Pandas
    • Small business or agriculture-related demonstrations

🚀 Features
    • Calculate:
        ◦ Total cost price
        ◦ Total selling price
        ◦ Profit or loss
        ◦ Percentage profit
    • Supports multiple products:
        ◦ Maize
        ◦ Beans
        ◦ Millet
    • Saves sales data automatically to CSV files:
        ◦ Maize_data.csv
        ◦ Beans_data.csv
        ◦ Millet_data.csv
    • Menu-driven and easy to use
    • Runs continuously until the user exits

🛠️ Technologies Used
    • Python 3
    • Pandas
    • CSV file handling
    • Command Line Interface (CLI)

📂 Project Structure
profit-calculator-python/
│
├── Profit_calculator.py
├── Maize_data.csv      (generated after running)
├── Beans_data.csv      (generated after running)
├── Millet_data.csv     (generated after running)
└── README.md

▶️ How to Run the Project
1️⃣ Clone the Repository
git clone https://github.com/your-username/profit-calculator-python.git
2️⃣ Navigate into the Project Folder
cd profit-calculator-python
3️⃣ Install Required Dependency
pip install pandas
4️⃣ Run the Program
python Profit_calculator.py

🧑‍💻 How the Program Works
    1. The program displays a menu of products.
    2. The user selects a product (Maize, Beans, or Millet).
    3. The user enters:
        ◦ Cost price
        ◦ Selling price
        ◦ Quantity sold
    4. The program calculates:
        ◦ Profit or loss
        ◦ Percentage profit
    5. The transaction is saved to a CSV file.
    6. The user chooses to continue or exit.

📈 Sample Output
The total cost price =  200 USD
The total selling price =  260 USD
You earned a profit of =  60 USD
Your percentage profit =  30 %
You made a good profit today

🎯 Learning Objectives
    • Understand Python functions and loops
    • Work with user input
    • Perform basic business calculations
    • Store structured data using Pandas
    • Export data to CSV files

🔮 Possible Improvements (Future Work)
    • Input validation for non-numeric values
    • Append records instead of overwriting CSV files
    • Add date/time of transaction
    • Add more products
    • Convert to a GUI or web application

📜 License
This project is open-source and available for learning and educational purposes.

✨ Author
Emmanuel Gidudu
Python Instructor | Software Developer | Educator
