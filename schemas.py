from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class MaysonPlatformAuthOtp(BaseModel):
    email: str
    otp: str
    validity: Optional[str]=None
    created_at: datetime.time


class ReadMaysonPlatformAuthOtp(BaseModel):
    email: str
    otp: str
    validity: Optional[str]=None
    created_at: datetime.time
    class Config:
        from_attributes = True


class Users(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    mobile: Optional[str]=None


class ReadUsers(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    mobile: Optional[str]=None
    class Config:
        from_attributes = True


class Newtable(BaseModel):
    email: Optional[str]=None
    mobile: Optional[Union[int, float]]=None
    password: Optional[str]=None


class ReadNewtable(BaseModel):
    email: Optional[str]=None
    mobile: Optional[Union[int, float]]=None
    password: Optional[str]=None
    class Config:
        from_attributes = True


class Emp1(BaseModel):
    id: int
    email: Optional[str]=None
    password: Optional[str]=None


class ReadEmp1(BaseModel):
    id: int
    email: Optional[str]=None
    password: Optional[str]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    name: Optional[str]=None
    price: Optional[str]=None


class ReadProducts(BaseModel):
    name: Optional[str]=None
    price: Optional[str]=None
    class Config:
        from_attributes = True


class Students(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None


class ReadStudents(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    class Config:
        from_attributes = True


class AbgUsers(BaseModel):
    email: Optional[str]=None
    mobile: Optional[Union[int, float]]=None
    password: Optional[str]=None


class ReadAbgUsers(BaseModel):
    email: Optional[str]=None
    mobile: Optional[Union[int, float]]=None
    password: Optional[str]=None
    class Config:
        from_attributes = True


class MaysonRequestLogger(BaseModel):
    ts_utc: Optional[datetime.time]=None
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[float]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    style: Optional[str]=None
    message: Optional[str]=None
    query_params: Optional[str]=None


class ReadMaysonRequestLogger(BaseModel):
    ts_utc: Optional[datetime.time]=None
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[float]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    style: Optional[str]=None
    message: Optional[str]=None
    query_params: Optional[str]=None
    class Config:
        from_attributes = True


class ItemsSold(BaseModel):
    quantity: Optional[Union[int, float]]=None
    price_per_item: Optional[Union[int, float]]=None
    price: Optional[float]=None


class ReadItemsSold(BaseModel):
    quantity: Optional[Union[int, float]]=None
    price_per_item: Optional[Union[int, float]]=None
    price: Optional[float]=None
    class Config:
        from_attributes = True


class ShivamAuth(BaseModel):
    email: str
    password: str
    mobile: str


class ReadShivamAuth(BaseModel):
    email: str
    password: str
    mobile: str
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    mobile: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    mobile: Optional[str]=None

    class Config:
        from_attributes = True



class PostProducts(BaseModel):
    name: Optional[str]=None
    price: Optional[str]=None

    class Config:
        from_attributes = True



class PostEmp1(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None

    class Config:
        from_attributes = True



class PutEmp1Id(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None

    class Config:
        from_attributes = True



class PostMaysonPlatformAuth(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    is_verified: Optional[str]=None
    created_at: Any = Field(...)

    class Config:
        from_attributes = True



class PutMaysonPlatformAuthId(BaseModel):
    id: Union[int, float] = Field(...)
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    is_verified: Optional[str]=None
    created_at: Any = Field(...)

    class Config:
        from_attributes = True



class PostNewtable(BaseModel):
    email: Optional[str]=None
    mobile: Optional[Union[int, float]]=None
    password: Optional[str]=None

    class Config:
        from_attributes = True



class PostShivamAuth(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    mobile: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutShivamAuthId(BaseModel):
    id: Union[int, float] = Field(...)
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)
    mobile: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostItemsSold(BaseModel):
    quantity: Optional[Union[int, float]]=None
    price_per_item: Optional[Union[int, float]]=None
    price: Optional[Any]=None

    class Config:
        from_attributes = True



class PutItemsSoldItemId(BaseModel):
    item_id: Union[int, float] = Field(...)
    quantity: Optional[Union[int, float]]=None
    price_per_item: Optional[Union[int, float]]=None
    price: Optional[Any]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthOtpEmailLogin(BaseModel):
    email: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostStudents(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None

    class Config:
        from_attributes = True



class PutStudentsId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None

    class Config:
        from_attributes = True



class PutNewtableId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    mobile: Optional[Union[int, float]]=None
    password: Optional[str]=None

    class Config:
        from_attributes = True



class PostMaysonRequestLogger(BaseModel):
    ts_utc: Optional[Any]=None
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[Any]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    style: Optional[str]=None
    message: Optional[str]=None
    query_params: Optional[str]=None

    class Config:
        from_attributes = True



class PutMaysonRequestLoggerId(BaseModel):
    id: Union[int, float] = Field(...)
    ts_utc: Optional[Any]=None
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[Any]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    style: Optional[str]=None
    message: Optional[str]=None
    query_params: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuth2faEmailVerify(BaseModel):
    email: str = Field(..., max_length=100)
    otp: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostMaysonPlatformAuthOtp(BaseModel):
    email: str = Field(..., max_length=100)
    otp: str = Field(..., max_length=100)
    validity: Optional[str]=None
    created_at: Any = Field(...)

    class Config:
        from_attributes = True



class PutMaysonPlatformAuthOtpId(BaseModel):
    id: Union[int, float] = Field(...)
    email: str = Field(..., max_length=100)
    otp: str = Field(..., max_length=100)
    validity: Optional[str]=None
    created_at: Any = Field(...)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuth2faEmailLogin(BaseModel):
    email: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutProductsId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    price: Optional[str]=None

    class Config:
        from_attributes = True



class PostAbgUsers(BaseModel):
    email: Optional[str]=None
    mobile: Optional[Union[int, float]]=None
    password: Optional[str]=None

    class Config:
        from_attributes = True



class PutAbgUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    mobile: Optional[Union[int, float]]=None
    password: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthOtpEmailVerify(BaseModel):
    email: str = Field(..., max_length=100)
    otp: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuth2faEmailRegister(BaseModel):
    otp: str = Field(..., max_length=100)
    validity: str = Field(..., max_length=100)
    created_at: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProductsIdQueryParams(BaseModel):
    """Query parameter validation for get_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEmp1IdQueryParams(BaseModel):
    """Query parameter validation for get_emp1_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMaysonPlatformAuthIdQueryParams(BaseModel):
    """Query parameter validation for get_mayson_platform_auth_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNewtableIdQueryParams(BaseModel):
    """Query parameter validation for get_newtable_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetShivamAuthIdQueryParams(BaseModel):
    """Query parameter validation for get_shivam_auth_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetItemsSoldItemIdQueryParams(BaseModel):
    """Query parameter validation for get_items_sold_item_id"""
    item_id: int = Field(..., ge=1, description="Item Id")

    class Config:
        populate_by_name = True


class GetStudentsIdQueryParams(BaseModel):
    """Query parameter validation for get_students_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNewtableIdQueryParams(BaseModel):
    """Query parameter validation for delete_newtable_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteStudentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_students_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteShivamAuthIdQueryParams(BaseModel):
    """Query parameter validation for delete_shivam_auth_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMaysonRequestLoggerIdQueryParams(BaseModel):
    """Query parameter validation for get_mayson_request_logger_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMaysonRequestLoggerIdQueryParams(BaseModel):
    """Query parameter validation for delete_mayson_request_logger_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteItemsSoldItemIdQueryParams(BaseModel):
    """Query parameter validation for delete_items_sold_item_id"""
    item_id: int = Field(..., ge=1, description="Item Id")

    class Config:
        populate_by_name = True


class GetMaysonPlatformAuthOtpIdQueryParams(BaseModel):
    """Query parameter validation for get_mayson_platform_auth_otp_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMaysonPlatformAuthOtpIdQueryParams(BaseModel):
    """Query parameter validation for delete_mayson_platform_auth_otp_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEmp1IdQueryParams(BaseModel):
    """Query parameter validation for delete_emp1_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductsIdQueryParams(BaseModel):
    """Query parameter validation for delete_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAbgUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_abg_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAbgUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_abg_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMaysonPlatformAuthIdQueryParams(BaseModel):
    """Query parameter validation for delete_mayson_platform_auth_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
