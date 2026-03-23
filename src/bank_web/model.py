from pydantic import BaseModel
from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime, date
from decimal import Decimal


class Address(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True) 
  city: str | None=Field(default=None)
  state: str | None=Field(default=None)
  country: str | None=Field(default=None)
  pincode: str | None=Field(default=None)
  latitude: float | None=Field(default=None)
  longitude: float | None=Field(default=None)


class Bank(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True) 
  name: str | None=Field(default=None)
  phone:  str | None=Field(default=None)
  email: str = Field(index=True, unique=True)
  address_id: int | None=Field(default=None, foreign_key="address.id")  
  address: Address | None= Relationship()


class Customer(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True) 
  name: str | None=Field(default=None)
  gender: str | None=Field(default=None)
  dob: date | None=Field(default=None)
  phone:  str | None=Field(default=None)
  email: str = Field(index=True, unique=True)
  address_id: int | None=Field(default=None, foreign_key="address.id") 
  address: Address | None= Relationship()


class Branch(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True) 
  name: str | None=Field(default=None)
  phone:  str | None=Field(default=None)
  email: str = Field(index=True, unique=True)
  address_id: int | None=Field(default=None, foreign_key="address.id") 
  address: Address | None= Relationship()


class Employee(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True) 
  name: str | None=Field(default=None)
  phone:  str | None=Field(default=None)
  email: str = Field(index=True, unique=True)
  address_id: int | None=Field(default=None, foreign_key="address.id") 
  address: Address | None= Relationship()
  branch_id: int | None=Field(default=None, foreign_key="branch.id") 
  branch: Branch | None= Relationship()
  joining_date: date | None= Field(default=None)


class Salary(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  employee_id: int | None=Field(default=None, foreign_key="employee.id") 
  employee:  Employee | None= Relationship()
  amount: Decimal | None=Field(default=None)
  status: int | None=Field(default=None)
  payment_date: date | None=Field(default=None)


class Account(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True) 
  number: str = Field(unique=True)
  customer_id: int | None=Field(default=None, foreign_key="customer.id") 
  customer: Customer | None= Relationship()
  branch_id: int | None=Field(default=None, foreign_key="branch.id") 
  branch: Branch | None= Relationship()
  type: str | None=Field(default=None)
  balance: Decimal = Field(default=0)
  status: str | None=Field(default=None)


class Card(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  account_id: int | None=Field(default=None, foreign_key="account.id") 
  account: Account | None= Relationship()
  number: str | None=Field(default=None)
  type: str | None=Field(default=None)
  expiry_date: date | None= Field(default=None)
  joining_date: date | None= Field(default=None)
  card_token: str | None=Field(default=None)
  status: str | None=Field(default=None)


class Loan(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  customer_id: int | None=Field(default=None, foreign_key="customer.id")
  customer: Customer | None= Relationship()
  type: str | None=Field(default=None)
  amount: Decimal | None=Field(default=None)
  interest: Decimal | None=Field(default=None)
  start_date: date | None= Field(default=None)
  end_date: date | None= Field(default=None)
  status: str | None=Field(default=None)


class Atm(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  branch_id: int | None=Field(default=None, foreign_key="branch.id")
  branch: Branch | None=Relationship()
  location: str | None=Field(default=None)
  status: str | None=Field(default=None)


class Transfer(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  account_id: int | None=Field(default=None, foreign_key="account.id") 
  account: Account | None= Relationship()
  customer_id: int | None=Field(default=None, foreign_key="customer.id") 
  customer: Customer | None= Relationship()
  amount: Decimal | None=Field(default=None)
  status: int | None=Field(default=None)



class Transaction(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    from_account_id: int = Field(foreign_key="account.id")
    to_account_id: int = Field(foreign_key="account.id")
    from_account: Account = Relationship(
        sa_relationship_kwargs={"foreign_keys": "[Transaction.from_account_id]"}
    )
    to_account: Account = Relationship(
        sa_relationship_kwargs={"foreign_keys": "[Transaction.to_account_id]"}
    )
    reference_id: str = Field(default=None, index=True)
    type: str = Field(default=None)
    amount: Decimal = Field(default=None)
    date: datetime = Field(default=None)
    status: str = Field(default=None)


class Kyc(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  customer_id: int | None=Field(default=None, foreign_key="customer.id")
  customer: Customer | None=Relationship()
  aadhar_no: str = Field(unique=True)
  pan_no: str = Field(unique=True)
  kyc_date: date | None=Field(default=None)


class Fixed_Deposit(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  customer_id: int | None=Field(default=None, foreign_key="customer.id")
  customer: Customer | None=Relationship()
  amount: Decimal | None=Field(default=None)
  interest: Decimal | None=Field(default=None)
  status: str | None=Field(default=None)