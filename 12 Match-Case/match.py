# Q1
choice = int(input("Enter your choice: "))

match choice:
    case 1:
        print("You selected Pizza")
    case 2:
        print("You selected Burger")
    case 3:
        print("You selected Pasta")
    case 4:
        print("You selected Sandwich")
    case _:
        print("Invalid Menu Choice")


# Q2
choice = int(input("Enter choice: "))

match choice:
    case 1:
        print("Wi-Fi Selected")
    case 2:
        print("Bluetooth Selected")
    case 3:
        print("Mobile Data Selected")
    case 4:
        print("Airplane Mode Selected")
    case 5:
        print("Exit")
    case _:
        print("Invalid Setting")


# Q3
choice = int(input("Enter choice: "))

match choice:
    case 1:
        print("Check Balance Selected")
    case 2:
        print("Withdraw Money Selected")
    case 3:
        print("Deposit Money Selected")
    case 4:
        print("Change PIN Selected")
    case 5:
        print("Exit")
    case _:
        print("Invalid Choice")


# Q4
signal = input("Enter signal: ")

match signal:
    case "red":
        print("Stop")
    case "yellow":
        print("Wait")
    case "green":
        print("Go")
    case _:
        print("Invalid Signal")


# Q5
choice = int(input("Enter choice: "))

match choice:
    case 1:
        print("Opening Profile")
    case 2:
        print("Opening Courses")
    case 3:
        print("Opening Marks")
    case 4:
        print("Opening Attendance")
    case 5:
        print("Logout")
    case _:
        print("Invalid Choice")


# Q6
choice = int(input("Enter category: "))

match choice:
    case 1:
        print("Opening Electronics")
    case 2:
        print("Opening Clothing")
    case 3:
        print("Opening Books")
    case 4:
        print("Opening Grocery")
    case 5:
        print("Exit")
    case _:
        print("Invalid Category")


# Q7
choice = int(input("Enter service: "))

match choice:
    case 1:
        print("Opening Account Balance")
    case 2:
        print("Opening Mini Statement")
    case 3:
        print("Opening Fund Transfer")
    case 4:
        print("Opening Bill Payment")
    case 5:
        print("Opening Customer Support")
    case _:
        print("Invalid Service")


# Q8
choice = int(input("Enter show: "))

match choice:
    case 1:
        print("Morning Show Selected")
    case 2:
        print("Afternoon Show Selected")
    case 3:
        print("Evening Show Selected")
    case 4:
        print("Night Show Selected")
    case _:
        print("Invalid Show")


# Q9
weather = input("Enter weather: ")

match weather:
    case "sunny":
        print("Wear sunglasses")
    case "rainy":
        print("Carry an umbrella")
    case "cloudy":
        print("Weather may change")
    case "snowy":
        print("Wear warm clothes")
    case _:
        print("Unknown Weather")


# Q10
payment = input("Enter payment method: ")

match payment:
    case "upi":
        print("UPI Payment Selected")
    case "card":
        print("Card Payment Selected")
    case "cash":
        print("Cash Payment Selected")
    case "wallet":
        print("Wallet Payment Selected")
    case _:
        print("Invalid Payment Method")


# Q11
ext = input("Enter extension: ")

match ext:
    case "pdf":
        print("Document File")
    case "jpg" | "png":
        print("Image File")
    case "mp3":
        print("Audio File")
    case "mp4":
        print("Video File")
    case _:
        print("Unknown File Type")


# Q12
role = input("Enter role: ")

match role:
    case "admin":
        print("Full Access")
    case "teacher":
        print("Teacher Dashboard")
    case "student":
        print("Student Dashboard")
    case "guest":
        print("Limited Access")
    case _:
        print("Invalid Role")


# Q13
day = int(input("Enter day number: "))

match day:
    case 1 | 2 | 3 | 4 | 5:
        print("Weekday")
    case 6 | 7:
        print("Weekend")
    case _:
        print("Invalid Day")


# Q14
priority = int(input("Enter priority: "))

match priority:
    case 1 | 2:
        print("Normal Priority")
    case 3 | 4:
        print("Urgent Priority")
    case _:
        print("Invalid Priority")


# Q15
level = int(input("Enter membership level: "))

match level:
    case 1 | 2:
        print("Basic Membership")
    case 3 | 4:
        print("Premium Membership")
    case _:
        print("Invalid Membership")


# Q16
user = int(input("Enter user type: "))

match user:
    case 1:
        print("1. Courses  2. Marks  3. Attendance")
        option = int(input("Enter option: "))

        match option:
            case 1:
                print("Opening Student Courses")
            case 2:
                print("Opening Student Marks")
            case 3:
                print("Opening Student Attendance")
            case _:
                print("Invalid Option")

    case 2:
        print("1. Students  2. Enter Marks  3. Attendance")
        option = int(input("Enter option: "))

        match option:
            case 1:
                print("Opening Students")
            case 2:
                print("Enter Marks")
            case 3:
                print("Opening Attendance")
            case _:
                print("Invalid Option")

    case _:
        print("Invalid User")


# Q17
account = int(input("Enter account type: "))

match account:
    case 1 | 2:
        match account:
            case 1:
                print("Savings Account")
            case 2:
                print("Current Account")

        print("1. Check Balance  2. Deposit  3. Withdraw")
        option = int(input("Enter operation: "))

        match option:
            case 1:
                print("Check Balance Selected")
            case 2:
                print("Deposit Selected")
            case 3:
                print("Withdraw Selected")
            case _:
                print("Invalid Operation")

    case _:
        print("Invalid Account")


# Q18
category = int(input("Enter category: "))

match category:
    case 1:
        print("1. Mobile  2. Laptop  3. Headphones")
        product = int(input("Enter product: "))

        match product:
            case 1:
                print("Mobile Selected")
            case 2:
                print("Laptop Selected")
            case 3:
                print("Headphones Selected")
            case _:
                print("Invalid Product")

    case 2:
        print("1. Shirt  2. Jeans  3. Shoes")
        product = int(input("Enter product: "))

        match product:
            case 1:
                print("Shirt Selected")
            case 2:
                print("Jeans Selected")
            case 3:
                print("Shoes Selected")
            case _:
                print("Invalid Product")

    case _:
        print("Invalid Category")


# Q19
category = int(input("Enter category: "))

match category:
    case 1:
        print("1. Paneer  2. Dal  3. Veg Biryani")
        food = int(input("Enter food: "))

        match food:
            case 1:
                print("Paneer Selected")
            case 2:
                print("Dal Selected")
            case 3:
                print("Veg Biryani Selected")
            case _:
                print("Invalid Food")

    case 2:
        print("1. Chicken Biryani  2. Chicken Curry  3. Fish Fry")
        food = int(input("Enter food: "))

        match food:
            case 1:
                print("Chicken Biryani Selected")
            case 2:
                print("Chicken Curry Selected")
            case 3:
                print("Fish Fry Selected")
            case _:
                print("Invalid Food")

    case _:
        print("Invalid Category")


# Q20
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
op = input("Enter operator: ")

match op:
    case "+":
        print("Result =", a + b)
    case "-":
        print("Result =", a - b)
    case "*":
        print("Result =", a * b)
    case "/":
        if b != 0:
            print("Result =", a / b)
        else:
            print("Cannot divide by zero")
    case _:
        print("Invalid Operator")


# Q21
choice = int(input("Enter choice: "))
temp = float(input("Enter temperature: "))

match choice:
    case 1:
        print("Temperature =", (temp * 9/5) + 32, "F")
    case 2:
        print("Temperature =", (temp - 32) * 5/9, "C")
    case _:
        print("Invalid Choice")


# Q22
choice = int(input("Enter choice: "))
value = float(input("Enter value: "))

match choice:
    case 1:
        print(value * 1000, "meters")
    case 2:
        print(value / 1000, "kilometers")
    case 3:
        print(value * 1000, "grams")
    case 4:
        print(value / 1000, "kilograms")
    case _:
        print("Invalid Choice")


# Q23
account = int(input("Enter account type: "))

match account:
    case 1:
        print("Savings Account")
        amount = int(input("Enter amount: "))

        if amount > 0:
            print("Withdrawal Request Accepted")
        else:
            print("Invalid Amount")

    case 2:
        print("Current Account")
        amount = int(input("Enter amount: "))

        if amount > 0:
            print("Withdrawal Request Accepted")
        else:
            print("Invalid Amount")

    case _:
        print("Invalid Account")


# Q24
choice = int(input("Enter choice: "))

match choice:
    case 1:
        age = int(input("Enter age: "))

        if age >= 18:
            print("You can start the exam")
        else:
            print("You cannot start the exam")

    case 2:
        print("Opening Result")

    case 3:
        print("Exit")

    case _:
        print("Invalid Choice")


# Q25
choice = int(input("Enter ticket type: "))

match choice:
    case 1 | 2 | 3:
        age = int(input("Enter age: "))

        if age < 5:
            print("Free Entry")
        else:
            match choice:
                case 1:
                    print("Regular Ticket")
                case 2:
                    print("Premium Ticket")
                case 3:
                    print("VIP Ticket")

    case _:
        print("Invalid Ticket Type")


# Q26
device = int(input("Enter device: "))

match device:
    case 1:
        print("Light Controller Opened")
    case 2:
        print("Fan Controller Opened")
    case 3:
        print("AC Controller Opened")
    case 4:
        print("TV Controller Opened")
    case _:
        print("Invalid Device")


# Q27
choice = int(input("Enter department: "))

match choice:
    case 1:
        print("General Medicine")
    case 2:
        print("Cardiology")
    case 3:
        print("Orthopedics")
    case 4:
        print("Pediatrics")
    case 5:
        print("Emergency")
    case _:
        print("Invalid Department")


# Q28
choice = int(input("Enter choice: "))

match choice:
    case 1:
        print("Book Ticket")
    case 2:
        print("Cancel Ticket")
    case 3:
        print("Check PNR")
    case 4:
        print("Train Schedule")
    case 5:
        print("Exit")
    case _:
        print("Invalid Choice")


# Q29
choice = int(input("Enter choice: "))

match choice:
    case 1:
        print("Search Book")
    case 2:
        print("Issue Book")
    case 3:
        print("Return Book")
    case 4:
        print("View Issued Books")
    case 5:
        print("Exit")
    case _:
        print("Invalid Choice")


# Q30
status = input("Enter status: ")

match status:
    case "placed":
        print("Your order is placed")
    case "confirmed":
        print("Your order is confirmed")
    case "preparing":
        print("Your order is being prepared")
    case "out_for_delivery":
        print("Your order is on the way")
    case "delivered":
        print("Your order is delivered")
    case "cancelled":
        print("Your order is cancelled")
    case _:
        print("Invalid Status")


# Q31
bank = int(input("Enter banking type: "))

match bank:
    case 1:
        print("1. Balance  2. Transfer  3. Loan")
        option = int(input("Enter option: "))

        match option:
            case 1:
                print("Balance Selected")
            case 2:
                print("Transfer Selected")
            case 3:
                print("Loan Selected")
            case _:
                print("Invalid Option")

    case 2:
        print("1. Balance  2. Payroll  3. Business Loan")
        option = int(input("Enter option: "))

        match option:
            case 1:
                print("Balance Selected")
            case 2:
                print("Payroll Selected")
            case 3:
                print("Business Loan Selected")
            case _:
                print("Invalid Option")

    case _:
        print("Invalid Banking Type")


# Q32
role = int(input("Enter role: "))

match role:
    case 1:
        print("1. Marks  2. Attendance  3. Homework")
        option = int(input("Enter option: "))

        match option:
            case 1:
                print("Opening Marks")
            case 2:
                print("Opening Attendance")
            case 3:
                print("Opening Homework")
            case _:
                print("Invalid Option")

    case 2:
        print("1. Enter Marks  2. Attendance  3. Assign Homework")
        option = int(input("Enter option: "))

        match option:
            case 1:
                print("Enter Marks")
            case 2:
                print("Opening Attendance")
            case 3:
                print("Assign Homework")
            case _:
                print("Invalid Option")

    case 3:
        print("1. Child Marks  2. Child Attendance  3. Contact Teacher")
        option = int(input("Enter option: "))

        match option:
            case 1:
                print("Opening Child Marks")
            case 2:
                print("Opening Child Attendance")
            case 3:
                print("Contact Teacher")
            case _:
                print("Invalid Option")

    case _:
        print("Invalid Role")


# Q33
transport = int(input("Enter transport: "))

match transport:
    case 1:
        print("1. Economy  2. Business")
        option = int(input("Enter option: "))

        match option:
            case 1:
                print("Economy Selected")
            case 2:
                print("Business Selected")
            case _:
                print("Invalid Option")

    case 2:
        print("1. Sleeper  2. AC")
        option = int(input("Enter option: "))

        match option:
            case 1:
                print("Sleeper Selected")
            case 2:
                print("AC Selected")
            case _:
                print("Invalid Option")

    case 3:
        print("1. Ordinary  2. Volvo")
        option = int(input("Enter option: "))

        match option:
            case 1:
                print("Ordinary Selected")
            case 2:
                print("Volvo Selected")
            case _:
                print("Invalid Option")

    case _:
        print("Invalid Transport")


# Q34
choice = int(input("Enter choice: "))

match choice:
    case 1:
        print("Start Game")

    case 2:
        print("Load Game")

    case 3:
        print("1. Sound  2. Graphics  3. Controls")
        option = int(input("Enter option: "))

        match option:
            case 1:
                print("Sound Settings")
            case 2:
                print("Graphics Settings")
            case 3:
                print("Controls Settings")
            case _:
                print("Invalid Option")

    case 4:
        print("Exit")

    case _:
        print("Invalid Choice")


# Q35
category = int(input("Enter category: "))

match category:
    case 1:
        print("1. Soup  2. Spring Roll  3. Garlic Bread")
        item = int(input("Enter item: "))

        match item:
            case 1:
                print("Soup Selected")
            case 2:
                print("Spring Roll Selected")
            case 3:
                print("Garlic Bread Selected")
            case _:
                print("Invalid Item")

    case 2:
        print("1. Pizza  2. Pasta  3. Biryani")
        item = int(input("Enter item: "))

        match item:
            case 1:
                print("Pizza Selected")
            case 2:
                print("Pasta Selected")
            case 3:
                print("Biryani Selected")
            case _:
                print("Invalid Item")

    case 3:
        print("1. Ice Cream  2. Cake  3. Gulab Jamun")
        item = int(input("Enter item: "))

        match item:
            case 1:
                print("Ice Cream Selected")
            case 2:
                print("Cake Selected")
            case 3:
                print("Gulab Jamun Selected")
            case _:
                print("Invalid Item")

    case 4:
        print("1. Coffee  2. Tea  3. Juice")
        item = int(input("Enter item: "))

        match item:
            case 1:
                print("Coffee Selected")
            case 2:
                print("Tea Selected")
            case 3:
                print("Juice Selected")
            case _:
                print("Invalid Item")

    case _:
        print("Invalid Category")


# Q36
payment = int(input("Enter payment type: "))

match payment:
    case 1:
        print("1. Scan QR  2. Enter UPI ID")
        option = int(input("Enter option: "))

        match option:
            case 1:
                print("Scan QR Selected")
            case 2:
                print("Enter UPI ID")
            case _:
                print("Invalid Option")

    case 2:
        print("1. Credit Card  2. Debit Card")
        option = int(input("Enter option: "))

        match option:
            case 1:
                print("Credit Card Selected")
            case 2:
                print("Debit Card Selected")
            case _:
                print("Invalid Option")

    case 3:
        print("1. Add Money  2. Pay Using Wallet")
        option = int(input("Enter option: "))

        match option:
            case 1:
                print("Add Money Selected")
            case 2:
                print("Pay Using Wallet")
            case _:
                print("Invalid Option")

    case _:
        print("Invalid Payment Type")


# Q37
subject = int(input("Enter subject: "))

match subject:
    case 1:
        print("1. Python  2. Java  3. C++")
        option = int(input("Enter option: "))

        match option:
            case 1:
                print("Python Selected")
            case 2:
                print("Java Selected")
            case 3:
                print("C++ Selected")
            case _:
                print("Invalid Option")

    case 2:
        print("1. Algebra  2. Calculus  3. Statistics")
        option = int(input("Enter option: "))

        match option:
            case 1:
                print("Algebra Selected")
            case 2:
                print("Calculus Selected")
            case 3:
                print("Statistics Selected")
            case _:
                print("Invalid Option")

    case 3:
        print("1. English  2. Presentation  3. Interview Skills")
        option = int(input("Enter option: "))

        match option:
            case 1:
                print("English Selected")
            case 2:
                print("Presentation Selected")
            case 3:
                print("Interview Skills Selected")
            case _:
                print("Invalid Option")

    case _:
        print("Invalid Subject")


# Q38
choice = int(input("Enter choice: "))

match choice:
    case 1:
        print("1. Start  2. Stop")
        option = int(input("Enter option: "))

        match option:
            case 1:
                print("Engine Started")
            case 2:
                print("Engine Stopped")
            case _:
                print("Invalid Option")

    case 2:
        print("1. Headlights  2. Indicators  3. Hazard Lights")
        option = int(input("Enter option: "))

        match option:
            case 1:
                print("Headlights On")
            case 2:
                print("Indicators On")
            case 3:
                print("Hazard Lights On")
            case _:
                print("Invalid Option")

    case 3:
        print("1. Play  2. Pause  3. Next  4. Previous")
        option = int(input("Enter option: "))

        match option:
            case 1:
                print("Playing Music")
            case 2:
                print("Music Paused")
            case 3:
                print("Next Song")
            case 4:
                print("Previous Song")
            case _:
                print("Invalid Option")

    case 4:
        print("1. Start Navigation  2. Stop Navigation")
        option = int(input("Enter option: "))

        match option:
            case 1:
                print("Navigation Started")
            case 2:
                print("Navigation Stopped")
            case _:
                print("Invalid Option")

    case _:
        print("Invalid Choice")


# Q39
role = int(input("Enter role: "))

match role:
    case 1:
        print("1. Profile  2. Apply Leave  3. Salary")
        option = int(input("Enter option: "))

        match option:
            case 1:
                print("Opening Profile")

            case 2:
                days = int(input("Enter leave days: "))

                if days > 0:
                    print("Leave Request Submitted")
                else:
                    print("Invalid Leave Days")

            case 3:
                print("Opening Salary")

            case _:
                print("Invalid Option")

    case 2:
        print("1. View Team  2. Approve Leave  3. Reports")
        option = int(input("Enter option: "))

        match option:
            case 1:
                print("Opening Team")
            case 2:
                print("Approve Leave")
            case 3:
                print("Opening Reports")
            case _:
                print("Invalid Option")

    case _:
        print("Invalid Role")


# Q40
role = int(input("Enter role: "))

match role:
    case 1:
        print("1. Profile  2. Marks  3. Attendance  4. Courses")
        option = int(input("Enter option: "))

        match option:
            case 1:
                print("Opening Student Profile")
            case 2:
                print("Opening Student Marks")
            case 3:
                print("Opening Student Attendance")
            case 4:
                print("Opening Student Courses")
            case _:
                print("Invalid Option")

    case 2:
        print("1. Students  2. Enter Marks  3. Attendance  4. Courses")
        option = int(input("Enter option: "))

        match option:
            case 1:
                print("Opening Students")
            case 2:
                print("Enter Marks")
            case 3:
                print("Opening Attendance")
            case 4:
                print("Opening Courses")
            case _:
                print("Invalid Option")

    case 3:
        print("1. Fees  2. Admissions  3. Notices  4. Departments")
        option = int(input("Enter option: "))

        match option:
            case 1:
                print("Opening Fees")
            case 2:
                print("Opening Admissions")
            case 3:
                print("Opening Notices")
            case 4:
                print("Opening Departments")
            case _:
                print("Invalid Option")

    case _:
        print("Invalid Role")