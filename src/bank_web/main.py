from fastapi import FastAPI, Depends, HTTPException
from sqlmodel import Session, select
from .model import Address, Bank, Customer, Branch, Employee, Salary, Account, Card, Loan, Atm, Kyc, Fixed_Deposit, Transaction
from .database import get_session


app=FastAPI()


@app.post("/Address/")
def create_Address(address: Address, session: Session=Depends(get_session)):
  session.add(address)
  session.commit()
  session.refresh(address)
  return address

@app.get("/Address/")
def get_Address(session: Session=Depends(get_session)):
  address = session.exec(select(Address)).all()
  return address

@app.get("/Address/{address_id}")
def get_Address_by_id(address_id:int, session: Session=Depends(get_session)):
  address= session.get(Address, address_id)
  return address

@app.delete("/Address/{address_id}", status_code=204)
def delete_Address(address_id: int, session: Session=Depends(get_session)):
    address = session.get(Address, address_id)
    if not address:
        raise HTTPException(status_code=404, detail="Address not found")
    session.delete(address)
    session.commit()
    return {"detail": f"Address {address_id} deleted"}

# Delete all Address
@app.delete("/Address", status_code=204)
def delete_all_Address(session: Session=Depends(get_session)):
    address = session.exec(select(Address)).all()
    for address in address:
        session.delete(address)
    session.commit()
    return {"detail": "All Address deleted"}



@app.post("/Bank/")
def create_Bank(bank: Bank, session: Session=Depends(get_session)):
  session.add(bank)
  session.commit()
  session.refresh(bank)
  return bank

@app.get("/Bank/")
def get_Bank(session: Session=Depends(get_session)):
  bank = session.exec(select(Bank)).all()
  return bank

@app.get("/Bank/{bank_id}")
def get_Bank_by_id(bank_id:int, session: Session=Depends(get_session)):
  bank= session.get(Bank, bank_id)
  return bank

@app.delete("/Bank/{bank_id}", status_code=204)
def delete_Bank(bank_id: int, session: Session=Depends(get_session)):
    bank = session.get(Bank, bank_id)
    if not bank:
        raise HTTPException(status_code=404, detail="Bank not found")
    session.delete(bank)
    session.commit()
    return {"detail": f"Bank {bank_id} deleted"}

# Delete all Bank
@app.delete("/Bank", status_code=204)
def delete_all_Bank(session: Session=Depends(get_session)):
    bank = session.exec(select(Bank)).all()
    for bank in bank:
        session.delete(bank)
    session.commit()
    return {"detail": "All Bank deleted"}

@app.post("/Customers/")
def create_Customer(customer: Customer, session: Session=Depends(get_session)):
  session.add(customer)
  session.commit()
  session.refresh(customer)
  return customer

@app.get("/Customers/")
def get_Customers(session: Session=Depends(get_session)):
  customer = session.exec(select(Customer)).all()
  return customer

@app.get("/Customer/{customer_id}")
def get_Customer_by_id(customer_id:int, session: Session=Depends(get_session)):
  customer= session.get(Customer, customer_id)
  return customer

@app.delete("/Customer/{customer_id}", status_code=204)
def delete_Customers(customer_id: int, session: Session=Depends(get_session)):
    customer = session.get(Customer, customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="customer not found")
    session.delete(customer)
    session.commit()
    return {"detail": f"Customer {customer_id} deleted"}

# Delete all Customers
@app.delete("/Customers", status_code=204)
def delete_all_Customers(session: Session=Depends(get_session)):
    customer = session.exec(select(Customer)).all()
    for customer in customer:
        session.delete(customer)
    session.commit()
    return {"detail": "All Customers deleted"}

@app.post("/Branch/")
def create_Branch(branch: Branch, session: Session=Depends(get_session)):
  session.add(branch)
  session.commit()
  session.refresh(branch)
  return branch

@app.get("/Branch/")
def get_Branch(session: Session=Depends(get_session)):
  branch = session.exec(select(Branch)).all()
  return branch

@app.get("/Branch/{branch_id}")
def get_Branch_by_id(branch_id:int, session: Session=Depends(get_session)):
  branch= session.get(Branch, branch_id)
  return branch

@app.delete("/Branch/{branch_id}", status_code=204)
def delete_Branch(branch_id: int, session: Session=Depends(get_session)):
    branch = session.get(Branch, branch_id)
    if not branch:
        raise HTTPException(status_code=404, detail="Branch not found")
    session.delete(branch)
    session.commit()
    return {"detail": f"Branch {branch_id} deleted"}

# Delete all Branch
@app.delete("/Branch", status_code=204)
def delete_all_Branch(session: Session=Depends(get_session)):
    branch = session.exec(select(Branch)).all()
    for branch in branch:
        session.delete(branch)
    session.commit()
    return {"detail": "All Branch deleted"}

@app.post("/Employee/")
def create_Employee(employee: Employee, session: Session=Depends(get_session)):
  session.add(employee)
  session.commit()
  session.refresh(employee)
  return employee

@app.get("/Employee/")
def get_Employee(session: Session=Depends(get_session)):
  employee = session.exec(select(Employee)).all()
  return employee

@app.get("/Employee/{employee_id}")
def get_Employee_by_id(employee_id:int, session: Session=Depends(get_session)):
  employee= session.get(Employee, employee_id)
  return employee

@app.delete("/Employee/{employee_id}", status_code=204)
def delete_Employee(employee_id: int, session: Session=Depends(get_session)):
    employee = session.get(Employee, employee_id)
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    session.delete(employee)
    session.commit()
    return {"detail": f"Employee {employee_id} deleted"}

# Delete all Employee
@app.delete("/Employee", status_code=204)
def delete_all_Employee(session: Session=Depends(get_session)):
    employee = session.exec(select(Employee)).all()
    for employee in employee:
        session.delete(employee)
    session.commit()
    return {"detail": "All Employee deleted"}

@app.post("/Salary/")
def create_Salary(salary: Salary, session: Session=Depends(get_session)):
  session.add(salary)
  session.commit()
  session.refresh(salary)
  return salary

@app.get("/Salary/")
def get_Salary(session: Session=Depends(get_session)):
  salary = session.exec(select(Salary)).all()
  return salary

@app.get("/Salary/{salary_id}")
def get_Salary_by_id(salary_id:int, session: Session=Depends(get_session)):
  salary= session.get(Salary, salary_id)
  return salary

@app.delete("/Salary/{salary_id}", status_code=204)
def delete_Salary(salary_id: int, session: Session=Depends(get_session)):
    salary = session.get(Salary, salary_id)
    if not salary:
        raise HTTPException(status_code=404, detail="Salary not found")
    session.delete(salary)
    session.commit()
    return {"detail": f"Salary {salary_id} deleted"}

# Delete all Salary
@app.delete("/Salary", status_code=204)
def delete_all_Salary(session: Session=Depends(get_session)):
    salary = session.exec(select(Salary)).all()
    for salary in salary:
        session.delete(salary)
    session.commit()
    return {"detail": "All Salary deleted"}

@app.post("/Account/")
def create_Account(account: Account, session: Session=Depends(get_session)):
  session.add(account)
  session.commit()
  session.refresh(account)
  return account

@app.get("/Account/")
def get_Account(session: Session=Depends(get_session)):
  account = session.exec(select(Account)).all()
  return account

@app.get("/Account/{account_id}")
def get_Account_by_id(account_id:int, session: Session=Depends(get_session)):
  account= session.get(Account, account_id)
  return account

@app.delete("/Account/{account_id}", status_code=204)
def delete_Account(account_id: int, session: Session=Depends(get_session)):
    account = session.get(Account, account_id)
    if not account:
        raise HTTPException(status_code=404, detail="Account not found")
    session.delete(account)
    session.commit()
    return {"detail": f"Account {account_id} deleted"}

# Delete all Account
@app.delete("/Account", status_code=204)
def delete_all_Account(session: Session=Depends(get_session)):
    account = session.exec(select(Account)).all()
    for account in account:
        session.delete(account)
    session.commit()
    return {"detail": "All Account deleted"}


@app.post("/Card/")
def create_Card(card: Card, session: Session=Depends(get_session)):
  session.add(card)
  session.commit()
  session.refresh(card)
  return card

@app.get("/Card/")
def get_Card(session: Session=Depends(get_session)):
  card = session.exec(select(Card)).all()
  return card

@app.get("/Card/{card_id}")
def get_Card_by_id(card_id:int, session: Session=Depends(get_session)):
  card= session.get(Card, card_id)
  return card

@app.delete("/Card/{card_id}", status_code=204)
def delete_Card(card_id: int, session: Session=Depends(get_session)):
    card = session.get(Card, card_id)
    if not card:
        raise HTTPException(status_code=404, detail="Card not found")
    session.delete(card)
    session.commit()
    return {"detail": f"Card {card_id} deleted"}

# Delete all Card
@app.delete("/Card", status_code=204)
def delete_all_Card(session: Session=Depends(get_session)):
    card = session.exec(select(Card)).all()
    for card in card:
        session.delete(card)
    session.commit()
    return {"detail": "All Card deleted"}

@app.post("/Loan/")
def create_Loan(loan: Loan, session: Session=Depends(get_session)):
  session.add(loan)
  session.commit()
  session.refresh(loan)
  return loan

@app.get("/Loan/")
def get_Loan(session: Session=Depends(get_session)):
  loan = session.exec(select(Loan)).all()
  return loan

@app.get("/Loan/{loan_id}")
def get_Loan_by_id(loan_id:int, session: Session=Depends(get_session)):
  loan= session.get(Loan, loan_id)
  return loan

@app.delete("/Loan/{loan_id}", status_code=204)
def delete_Loan(loan_id: int, session: Session=Depends(get_session)):
    loan = session.get(Loan, loan_id)
    if not loan:
        raise HTTPException(status_code=404, detail="Loan not found")
    session.delete(loan)
    session.commit()
    return {"detail": f"Loan {loan_id} deleted"}

# Delete all Loan
@app.delete("/Loan", status_code=204)
def delete_all_Loan(session: Session=Depends(get_session)):
    loan = session.exec(select(Loan)).all()
    for loan in loan:
        session.delete(loan)
    session.commit()
    return {"detail": "All Loan deleted"}

@app.post("/ATM/")
def create_ATM(atm: Atm, session: Session=Depends(get_session)):
   session.add(atm)
   session.commit()
   session.refresh(atm)
   return atm

@app.get("/ATM/")
def get_ATM(session: Session=Depends(get_session)):
   atm= session.exec(select(Atm)).all()
   return atm

@app.get("/ATM/{atm_id}")
def get_atm_by_id(atm_id: int, session: Session=Depends(get_session)):
   atm= session.get(Atm, atm_id)
   return atm

@app.delete("/ATM/{atm_id}", status_code=204)
def delete_ATM(atm_id: int, session: Session=Depends(get_session)):
   atm = session.get(Atm, atm_id)
   if not atm:
      raise HTTPException(status_code=404, detail="Atm not found")
   session.delete(atm)
   session.commit()
   return {"detail" : f"Atm {atm_id} deleted"}

@app.delete("/ATM", status_code=204)
def delete_all_ATM(session: Session=Depends(get_session)):
   atm= session.exec(select(Atm)).all()
   for atm in atm:
       session.delete(atm)
   session.commit()
   return {"detail": "Atm found"}

@app.post("/KYC/")
def create_KYC(kyc: Kyc, session: Session=Depends(get_session)):
  session.add(kyc)
  session.commit()
  session.refresh(kyc)
  return kyc

@app.get("/KYC/")
def get_KYC(session: Session=Depends(get_session)):
  kyc = session.exec(select(Kyc)).all()
  return kyc

@app.get("/KYC/{kyc_id}")
def get_KYC_by_id(kyc_id:int, session: Session=Depends(get_session)):
  kyc= session.get(Kyc, kyc_id)
  return kyc

@app.delete("/KYC/{kyc_id}", status_code=204)
def delete_KYC(kyc_id: int, session: Session=Depends(get_session)):
    kyc = session.get(Kyc, kyc_id)
    if not kyc:
        raise HTTPException(status_code=404, detail="Kyc not found")
    session.delete(kyc)
    session.commit()
    return {"detail": f"Kyc {kyc_id} deleted"}

# Delete all Kyc
@app.delete("/Kyc", status_code=204)
def delete_all_Transaction(session: Session=Depends(get_session)):
    kyc = session.exec(select(Kyc)).all()
    for kyc in kyc:
        session.delete(kyc)
    session.commit()
    return {"detail":  "Kyc deleted"}

@app.post("/Fixed_deposit/")
def create_Fixed_deposit(deposit: Fixed_Deposit, session: Session=Depends(get_session)):
  session.add(deposit)
  session.commit()
  session.refresh(deposit)
  return deposit

@app.get("/Fixed_deposit/")
def get_Fixed_deposit(session: Session=Depends(get_session)):
  deposit = session.exec(select(Fixed_Deposit)).all()
  return deposit

@app.get("/Fixed_deposit/{deposit_id}")
def get_Transaction_by_id(deposit_id:int, session: Session=Depends(get_session)):
  deposit= session.get(Fixed_Deposit, deposit_id)
  return deposit

@app.delete("/Fixed_deposit/{deposit_id}", status_code=204)
def delete_Fixed_deposit(deposit_id: int, session: Session=Depends(get_session)):
    deposit = session.get(Fixed_Deposit, deposit_id)
    if not deposit:
        raise HTTPException(status_code=404, detail="Fixed_deposit not found")
    session.delete(deposit)
    session.commit()
    return {"detail": f"Fixed_deposit {deposit_id} deleted"}

# Delete all Fixed_deposit
@app.delete("/Fixed_deposit", status_code=204)
def delete_all_Fixed_deposit(session: Session=Depends(get_session)):
    deposit = session.exec(select(Fixed_Deposit)).all()
    for deposit in deposit:
        session.delete(deposit)
    session.commit()
    return {"detail": "All Fixed_deposit deleted"}
  

@app.post("/Transaction/")
def create_Transaction(transaction: Transaction, session: Session=Depends(get_session)):
  session.add(transaction)
  session.commit()
  session.refresh(transaction)
  return transaction

@app.get("/Transaction/")
def get_Transaction(session: Session=Depends(get_session)):
  transaction = session.exec(select(Transaction)).all()
  return transaction

@app.get("/Transaction/{transaction_id}")
def get_Transaction_by_id(transaction_id:int, session: Session=Depends(get_session)):
  transaction= session.get(Transaction, transaction_id)
  return transaction

@app.delete("/Transaction/{transaction_id}", status_code=204)
def delete_Transaction(transaction_id: int, session: Session=Depends(get_session)):
    transaction = session.get(Transaction, transaction_id)
    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")
    session.delete(transaction)
    session.commit()
    return {"detail": f"Transaction {transaction_id} deleted"}

# Delete all Transaction
@app.delete("/Transaction", status_code=204)
def delete_all_Transaction(session: Session=Depends(get_session)):
    transaction = session.exec(select(Transaction)).all()
    for transaction in transaction:
        session.delete(transaction)
    session.commit()
    return {"detail": "All Transaction deleted"}