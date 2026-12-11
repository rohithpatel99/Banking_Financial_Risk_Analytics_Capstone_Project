from openpyxl import Workbook
from faker import Faker
import random
from datetime import datetime, timedelta
 
fake = Faker("en_IN")
 
# ---------------------------
# CREATE WORKBOOK
# ---------------------------
 
wb = Workbook()
 
# Remove default sheet
wb.remove(wb.active)
 
# ---------------------------
# SHEET 1 : BRANCH DETAILS
# ---------------------------
 
branch_sheet = wb.create_sheet("Branch_Details")
 
branch_sheet.append([
    "Branch_ID",
    "Branch_Name",
    "City",
    "Region"
])
 
cities = [
    "Hyderabad",
    "Bangalore",
    "Chennai",
    "Mumbai",
    "Delhi"
]
 
regions = [
    "South",
    "North",
    "East",
    "West"
]
 
branches = []
 
for i in range(1, 21):
 
    branch_id = f"BR{i:03}"
 
    branches.append(branch_id)
 
    branch_sheet.append([
        branch_id,
        f"Branch_{i}",
        random.choice(cities),
        random.choice(regions)
    ])
 
# ---------------------------
# SHEET 2 : CUSTOMER DETAILS
# ---------------------------
 
customer_sheet = wb.create_sheet("Customer_Details")
 
customer_sheet.append([
    "Customer_ID",
    "Customer_Name",
    "Age",
    "Employment_Type",
    "Monthly_Income",
    "City",
    "Branch_ID"
])
 
customer_ids = []
 
employment_types = [
    "Salaried",
    "Business",
    "Self-Employed"
]
 
for i in range(1, 501):
 
    customer_id = f"CUST{i:04}"
 
    customer_ids.append(customer_id)
 
    age = random.randint(18, 65)
    income = random.randint(20000, 150000)
 
    # Intentional issues
    if i == 10:
        age = None
 
    if i == 20:
        income = None
 
    if i == 30:
        age = 150
 
    if i == 40:
        income = -5000
 
    city = random.choice(cities)
 
    if i == 50:
        city = "HYD"
 
    if i == 51:
        city = "hyderabad"
 
    customer_sheet.append([
        customer_id,
        fake.name(),
        age,
        random.choice(employment_types),
        income,
        city,
        random.choice(branches)
    ])
 
# Duplicate customer record
customer_sheet.append([
    "CUST0050",
    fake.name(),
    35,
    "Salaried",
    50000,
    "Hyderabad",
    random.choice(branches)
])
 
# ---------------------------
# SHEET 3 : LOAN APPLICATIONS
# ---------------------------
 
loan_sheet = wb.create_sheet("Loan_Applications")
 
loan_sheet.append([
    "Loan_ID",
    "Customer_ID",
    "Loan_Type",
    "Loan_Amount",
    "Interest_Rate",
    "Loan_Tenure_Months",
    "EMI_Amount",
    "Application_Date",
    "Loan_Status",
    "Branch_ID"
])
 
loan_ids = []
 
loan_types = [
    "Personal",
    "Home",
    "Vehicle"
]
 
statuses = [
    "Approved",
    "Rejected",
    "Pending"
]
 
for i in range(1, 701):
 
    loan_id = f"LN{i:04}"
 
    loan_ids.append(loan_id)
 
    loan_amount = random.randint(
        50000,
        2000000
    )
 
    tenure = random.choice([
        12,
        24,
        36,
        48,
        60
    ])
 
    emi = round(
        loan_amount / tenure,
        2
    )
 
    status = random.choice(statuses)
 
    # inconsistent labels
    if i == 15:
        status = "APPROVED"
 
    if i == 25:
        status = "approved"
 
    loan_sheet.append([
        loan_id,
        random.choice(customer_ids),
        random.choice(loan_types),
        loan_amount,
        round(
            random.uniform(7, 15),
            2
        ),
        tenure,
        emi,
        (
            datetime.today()
            - timedelta(
                days=random.randint(30, 1000)
            )
        ).strftime("%Y-%m-%d"),
        status,
        random.choice(branches)
    ])
 
# ---------------------------
# SHEET 4 : REPAYMENT HISTORY
# ---------------------------
 
repayment_sheet = wb.create_sheet(
    "Repayment_History"
)
 
repayment_sheet.append([
    "Repayment_ID",
    "Loan_ID",
    "Due_Date",
    "Payment_Date",
    "Amount_Due",
    "Amount_Paid",
    "Payment_Status"
])
 
for i in range(1, 3001):
 
    repayment_id = f"REP{i:05}"
 
    loan_id = random.choice(
        loan_ids
    )
 
    due_date = (
        datetime.today()
        - timedelta(
            days=random.randint(1, 365)
        )
    )
 
    amount_due = random.randint(
        3000,
        50000
    )
 
    payment_case = random.choice([
        "Paid",
        "Partial",
        "Pending"
    ])
 
    if payment_case == "Paid":
 
        payment_date = due_date + timedelta(
            days=random.randint(
                -5,
                20
            )
        )
 
        amount_paid = amount_due
 
        payment_status = "Paid"
 
    elif payment_case == "Partial":
 
        payment_date = due_date + timedelta(
            days=random.randint(
                1,
                40
            )
        )
 
        amount_paid = int(
            amount_due * random.uniform(
                0.2,
                0.8
            )
        )
 
        payment_status = "Partial"
 
    else:
 
        payment_date = ""
 
        amount_paid = 0
 
        payment_status = "Pending"
 
    repayment_sheet.append([
        repayment_id,
        loan_id,
        due_date.strftime(
            "%Y-%m-%d"
        ),
        payment_date.strftime(
            "%Y-%m-%d"
        ) if payment_date != "" else "",
        amount_due,
        amount_paid,
        payment_status
    ])
 
# ---------------------------
# SAVE FILE
# ---------------------------
 
file_name = "Banking_Risk_Analysis_Raw.xlsx"
 
wb.save(file_name)
 
print("=" * 50)
print("Workbook Created Successfully")
print(file_name)
print("=" * 50)
 
print("Branches :", 20)
print("Customers :", 500)
print("Loans :", 700)
print("Repayments :", 3000)
 


 