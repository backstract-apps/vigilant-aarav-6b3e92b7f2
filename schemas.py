from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Customers(BaseModel):
    name: Optional[str]=None
    phone_number: Optional[str]=None
    email_address: Optional[str]=None
    company_id: Optional[int]=None


class ReadCustomers(BaseModel):
    name: Optional[str]=None
    phone_number: Optional[str]=None
    email_address: Optional[str]=None
    company_id: Optional[int]=None
    class Config:
        from_attributes = True


class Companies(BaseModel):
    company_name: Optional[str]=None
    main_address: Optional[str]=None


class ReadCompanies(BaseModel):
    company_name: Optional[str]=None
    main_address: Optional[str]=None
    class Config:
        from_attributes = True


class Interactions(BaseModel):
    interaction_date: Optional[datetime.date]=None
    communication_type: Optional[str]=None
    summary: Optional[str]=None
    customer_id: Optional[int]=None
    company_id: Optional[int]=None
    employee_id: Optional[int]=None


class ReadInteractions(BaseModel):
    interaction_date: Optional[datetime.date]=None
    communication_type: Optional[str]=None
    summary: Optional[str]=None
    customer_id: Optional[int]=None
    company_id: Optional[int]=None
    employee_id: Optional[int]=None
    class Config:
        from_attributes = True


class Opportunities(BaseModel):
    estimated_value: Optional[float]=None
    stage: Optional[str]=None
    expected_close_date: Optional[datetime.date]=None
    customer_id: Optional[int]=None
    company_id: Optional[int]=None
    employee_id: Optional[int]=None


class ReadOpportunities(BaseModel):
    estimated_value: Optional[float]=None
    stage: Optional[str]=None
    expected_close_date: Optional[datetime.date]=None
    customer_id: Optional[int]=None
    company_id: Optional[int]=None
    employee_id: Optional[int]=None
    class Config:
        from_attributes = True


class Employees(BaseModel):
    name: Optional[str]=None


class ReadEmployees(BaseModel):
    name: Optional[str]=None
    class Config:
        from_attributes = True




class PutCustomersCustomerId(BaseModel):
    customer_id: Optional[int]=None
    name: Optional[str]=None
    phone_number: Optional[str]=None
    email_address: Optional[str]=None
    company_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostCustomers(BaseModel):
    name: Optional[str]=None
    phone_number: Optional[str]=None
    email_address: Optional[str]=None
    company_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostCompanies(BaseModel):
    company_name: Optional[str]=None
    main_address: Optional[str]=None

    class Config:
        from_attributes = True



class PutCompaniesCompanyId(BaseModel):
    company_id: Optional[int]=None
    company_name: Optional[str]=None
    main_address: Optional[str]=None

    class Config:
        from_attributes = True



class PostInteractions(BaseModel):
    interaction_date: Optional[Any]=None
    communication_type: Optional[str]=None
    summary: Optional[str]=None
    customer_id: Optional[int]=None
    company_id: Optional[int]=None
    employee_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutInteractionsInteractionId(BaseModel):
    interaction_id: Optional[int]=None
    interaction_date: Optional[Any]=None
    communication_type: Optional[str]=None
    summary: Optional[str]=None
    customer_id: Optional[int]=None
    company_id: Optional[int]=None
    employee_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostOpportunities(BaseModel):
    estimated_value: Optional[str]=None
    stage: Optional[str]=None
    expected_close_date: Optional[Any]=None
    customer_id: Optional[int]=None
    company_id: Optional[int]=None
    employee_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutOpportunitiesOpportunityId(BaseModel):
    opportunity_id: Optional[int]=None
    estimated_value: Optional[str]=None
    stage: Optional[str]=None
    expected_close_date: Optional[Any]=None
    customer_id: Optional[int]=None
    company_id: Optional[int]=None
    employee_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostEmployees(BaseModel):
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PutEmployeesEmployeeId(BaseModel):
    employee_id: Optional[int]=None
    name: Optional[str]=None

    class Config:
        from_attributes = True

