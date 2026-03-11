from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path
from pathlib import Path
from jinja2 import Template, Environment, FileSystemLoader, select_autoescape
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from pathlib import Path
from jinja2 import Template, Environment, FileSystemLoader, select_autoescape
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from pathlib import Path
from jinja2 import Template, Environment, FileSystemLoader, select_autoescape
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    name: str = raw_data.name
    email: str = raw_data.email
    password: str = raw_data.password
    mobile: str = raw_data.mobile

    record_to_be_added = {
        "name": name,
        "email": email,
        "mobile": mobile,
        "password": password,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    email: str = raw_data.email
    password: str = raw_data.password
    mobile: str = raw_data.mobile

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "email": email,
            "mobile": mobile,
            "password": password,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    # define client

    try:
        print(f"callback: {request}")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_products(request: Request, db: Session):

    query = db.query(models.Products)

    products_all = query.all()
    products_all = (
        [new_data.to_dict() for new_data in products_all]
        if products_all
        else products_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_all": products_all},
    }
    return res


async def get_products_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))

    products_one = query.first()

    products_one = (
        (
            products_one.to_dict()
            if hasattr(products_one, "to_dict")
            else vars(products_one)
        )
        if products_one
        else products_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_one": products_one},
    }
    return res


async def post_products(
    request: Request,
    db: Session,
    raw_data: schemas.PostProducts,
):
    name: str = raw_data.name
    price: str = raw_data.price

    record_to_be_added = {"name": name, "price": price}
    new_products = models.Products(**record_to_be_added)
    db.add(new_products)
    db.commit()
    db.refresh(new_products)
    products_inserted_record = new_products.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_inserted_record": products_inserted_record},
    }
    return res


async def get_emp1(request: Request, db: Session):

    query = db.query(models.Emp1)

    emp1_all = query.all()
    emp1_all = [new_data.to_dict() for new_data in emp1_all] if emp1_all else emp1_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"emp1_all": emp1_all},
    }
    return res


async def get_emp1_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Emp1)
    query = query.filter(and_(models.Emp1.id == id))

    emp1_one = query.first()

    emp1_one = (
        (emp1_one.to_dict() if hasattr(emp1_one, "to_dict") else vars(emp1_one))
        if emp1_one
        else emp1_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"emp1_one": emp1_one},
    }
    return res


async def post_emp1(
    request: Request,
    db: Session,
    raw_data: schemas.PostEmp1,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password

    record_to_be_added = {"id": id, "email": email, "password": password}
    new_emp1 = models.Emp1(**record_to_be_added)
    db.add(new_emp1)
    db.commit()
    db.refresh(new_emp1)
    emp1_inserted_record = new_emp1.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"emp1_inserted_record": emp1_inserted_record},
    }
    return res


async def put_emp1_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutEmp1Id,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Emp1)
    query = query.filter(and_(models.Emp1.id == id))
    emp1_edited_record = query.first()

    if emp1_edited_record:
        for key, value in {"id": id, "email": email, "password": password}.items():
            setattr(emp1_edited_record, key, value)

        db.commit()

        db.refresh(emp1_edited_record)

        emp1_edited_record = (
            emp1_edited_record.to_dict()
            if hasattr(emp1_edited_record, "to_dict")
            else vars(emp1_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"emp1_edited_record": emp1_edited_record},
    }
    return res


async def get_mayson_platform_auth(request: Request, db: Session):

    query = db.query(models.MaysonPlatformAuth)

    mayson_platform_auth_all = query.all()
    mayson_platform_auth_all = (
        [new_data.to_dict() for new_data in mayson_platform_auth_all]
        if mayson_platform_auth_all
        else mayson_platform_auth_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mayson_platform_auth_all": mayson_platform_auth_all},
    }
    return res


async def get_mayson_platform_auth_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.MaysonPlatformAuth)
    query = query.filter(and_(models.MaysonPlatformAuth.id == id))

    mayson_platform_auth_one = query.first()

    mayson_platform_auth_one = (
        (
            mayson_platform_auth_one.to_dict()
            if hasattr(mayson_platform_auth_one, "to_dict")
            else vars(mayson_platform_auth_one)
        )
        if mayson_platform_auth_one
        else mayson_platform_auth_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mayson_platform_auth_one": mayson_platform_auth_one},
    }
    return res


async def post_mayson_platform_auth(
    request: Request,
    db: Session,
    raw_data: schemas.PostMaysonPlatformAuth,
):
    email: str = raw_data.email
    password: str = raw_data.password
    is_verified: str = raw_data.is_verified
    created_at: datetime.datetime = raw_data.created_at

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at": created_at,
        "is_verified": is_verified,
    }
    new_mayson_platform_auth = models.MaysonPlatformAuth(**record_to_be_added)
    db.add(new_mayson_platform_auth)
    db.commit()
    db.refresh(new_mayson_platform_auth)
    mayson_platform_auth_inserted_record = new_mayson_platform_auth.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "mayson_platform_auth_inserted_record": mayson_platform_auth_inserted_record
        },
    }
    return res


async def put_mayson_platform_auth_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMaysonPlatformAuthId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    is_verified: str = raw_data.is_verified
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.MaysonPlatformAuth)
    query = query.filter(and_(models.MaysonPlatformAuth.id == id))
    mayson_platform_auth_edited_record = query.first()

    if mayson_platform_auth_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at": created_at,
            "is_verified": is_verified,
        }.items():
            setattr(mayson_platform_auth_edited_record, key, value)

        db.commit()

        db.refresh(mayson_platform_auth_edited_record)

        mayson_platform_auth_edited_record = (
            mayson_platform_auth_edited_record.to_dict()
            if hasattr(mayson_platform_auth_edited_record, "to_dict")
            else vars(mayson_platform_auth_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "mayson_platform_auth_edited_record": mayson_platform_auth_edited_record
        },
    }
    return res


async def get_newtable(request: Request, db: Session):

    query = db.query(models.Newtable)

    newtable_all = query.all()
    newtable_all = (
        [new_data.to_dict() for new_data in newtable_all]
        if newtable_all
        else newtable_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"newtable_all": newtable_all},
    }
    return res


async def get_newtable_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Newtable)
    query = query.filter(and_(models.Newtable.id == id))

    newtable_one = query.first()

    newtable_one = (
        (
            newtable_one.to_dict()
            if hasattr(newtable_one, "to_dict")
            else vars(newtable_one)
        )
        if newtable_one
        else newtable_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"newtable_one": newtable_one},
    }
    return res


async def post_newtable(
    request: Request,
    db: Session,
    raw_data: schemas.PostNewtable,
):
    email: str = raw_data.email
    mobile: Union[int, float] = raw_data.mobile
    password: str = raw_data.password

    record_to_be_added = {"email": email, "mobile": mobile, "password": password}
    new_newtable = models.Newtable(**record_to_be_added)
    db.add(new_newtable)
    db.commit()
    db.refresh(new_newtable)
    newtable_inserted_record = new_newtable.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"newtable_inserted_record": newtable_inserted_record},
    }
    return res


async def get_shivam_auth(request: Request, db: Session):

    query = db.query(models.ShivamAuth)

    shivam_auth_all = query.all()
    shivam_auth_all = (
        [new_data.to_dict() for new_data in shivam_auth_all]
        if shivam_auth_all
        else shivam_auth_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"shivam_auth_all": shivam_auth_all},
    }
    return res


async def get_shivam_auth_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ShivamAuth)
    query = query.filter(and_(models.ShivamAuth.id == id))

    shivam_auth_one = query.first()

    shivam_auth_one = (
        (
            shivam_auth_one.to_dict()
            if hasattr(shivam_auth_one, "to_dict")
            else vars(shivam_auth_one)
        )
        if shivam_auth_one
        else shivam_auth_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"shivam_auth_one": shivam_auth_one},
    }
    return res


async def post_shivam_auth(
    request: Request,
    db: Session,
    raw_data: schemas.PostShivamAuth,
):
    email: str = raw_data.email
    password: str = raw_data.password
    mobile: str = raw_data.mobile

    record_to_be_added = {"email": email, "mobile": mobile, "password": password}
    new_shivam_auth = models.ShivamAuth(**record_to_be_added)
    db.add(new_shivam_auth)
    db.commit()
    db.refresh(new_shivam_auth)
    shivam_auth_inserted_record = new_shivam_auth.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"shivam_auth_inserted_record": shivam_auth_inserted_record},
    }
    return res


async def put_shivam_auth_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutShivamAuthId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    mobile: str = raw_data.mobile

    query = db.query(models.ShivamAuth)
    query = query.filter(and_(models.ShivamAuth.id == id))
    shivam_auth_edited_record = query.first()

    if shivam_auth_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "mobile": mobile,
            "password": password,
        }.items():
            setattr(shivam_auth_edited_record, key, value)

        db.commit()

        db.refresh(shivam_auth_edited_record)

        shivam_auth_edited_record = (
            shivam_auth_edited_record.to_dict()
            if hasattr(shivam_auth_edited_record, "to_dict")
            else vars(shivam_auth_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"shivam_auth_edited_record": shivam_auth_edited_record},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request, db: Session
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer YOUR_ACCESS_TOKEN_HERE",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "http://local.backstract.io/sigma/api/v1/sso/auth/google/login?collection_id=coll_ef9f57375cdf4a4493f43fdc487a97f7",
                    headers=headers,
                )

            res.raise_for_status()
            print(res.json())

        google_login()
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_items_sold(request: Request, db: Session):

    query = db.query(models.ItemsSold)

    items_sold_all = query.all()
    items_sold_all = (
        [new_data.to_dict() for new_data in items_sold_all]
        if items_sold_all
        else items_sold_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"items_sold_all": items_sold_all},
    }
    return res


async def get_items_sold_item_id(
    request: Request, db: Session, item_id: Union[int, float]
):

    query = db.query(models.ItemsSold)
    query = query.filter(and_(models.ItemsSold.item_id == item_id))

    items_sold_one = query.first()

    items_sold_one = (
        (
            items_sold_one.to_dict()
            if hasattr(items_sold_one, "to_dict")
            else vars(items_sold_one)
        )
        if items_sold_one
        else items_sold_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"items_sold_one": items_sold_one},
    }
    return res


async def post_items_sold(
    request: Request,
    db: Session,
    raw_data: schemas.PostItemsSold,
):
    quantity: Union[int, float] = raw_data.quantity
    price_per_item: Union[int, float] = raw_data.price_per_item
    price: float = raw_data.price

    record_to_be_added = {
        "price": price,
        "quantity": quantity,
        "price_per_item": price_per_item,
    }
    new_items_sold = models.ItemsSold(**record_to_be_added)
    db.add(new_items_sold)
    db.commit()
    db.refresh(new_items_sold)
    items_sold_inserted_record = new_items_sold.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"items_sold_inserted_record": items_sold_inserted_record},
    }
    return res


async def put_items_sold_item_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutItemsSoldItemId,
):
    item_id: Union[int, float] = raw_data.item_id
    quantity: Union[int, float] = raw_data.quantity
    price_per_item: Union[int, float] = raw_data.price_per_item
    price: float = raw_data.price

    query = db.query(models.ItemsSold)
    query = query.filter(and_(models.ItemsSold.item_id == item_id))
    items_sold_edited_record = query.first()

    if items_sold_edited_record:
        for key, value in {
            "price": price,
            "item_id": item_id,
            "quantity": quantity,
            "price_per_item": price_per_item,
        }.items():
            setattr(items_sold_edited_record, key, value)

        db.commit()

        db.refresh(items_sold_edited_record)

        items_sold_edited_record = (
            items_sold_edited_record.to_dict()
            if hasattr(items_sold_edited_record, "to_dict")
            else vars(items_sold_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"items_sold_edited_record": items_sold_edited_record},
    }
    return res


async def post_platform_auth_package_mayson_auth_otp_email_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthOtpEmailLogin,
):
    email: str = raw_data.email

    login_status: str = "Login initiated"

    random_otp = random.randint(int(100000), int(999999))

    record_to_be_added = {
        "otp": random_otp,
        "email": email,
        "validity": validity,
        "created_at": created_at,
    }
    new_mayson_platform_auth_otp = models.MaysonPlatformAuthOtp(**record_to_be_added)
    db.add(new_mayson_platform_auth_otp)
    db.commit()
    db.refresh(new_mayson_platform_auth_otp)
    post_user_otp = new_mayson_platform_auth_otp.to_dict()

    random_string = str(random_otp)

    email_body = "dear_user_code" + " " + random_string + " " + "end_user_code"

    msg = MIMEMultipart()
    msg["From"] = "abhigyan.pal@backstract.io"
    msg["To"] = raw_data.email
    msg["Subject"] = "Mayson User Registeration"
    jinja_env = Environment(
        loader=FileSystemLoader("templates"),
        autoescape=select_autoescape(["html", "xml"]),
    )
    template = jinja_env.get_template("otp.html")
    body = template.render(otp=random_string)
    msg.attach(MIMEText(body, "html"))
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login("abhigyan.pal@backstract.io", "oxwdkgqzafxcxmuw")
    server.sendmail("abhigyan.pal@backstract.io", raw_data.email, msg.as_string())
    server.quit()

    login_status = "OTP sent to email. Please verify login by going to /verify"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"login_status": login_status},
    }
    return res


async def get_students(request: Request, db: Session):

    query = db.query(models.Students)

    students_all = query.all()
    students_all = (
        [new_data.to_dict() for new_data in students_all]
        if students_all
        else students_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_all": students_all},
    }
    return res


async def get_students_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.id == id))

    students_one = query.first()

    students_one = (
        (
            students_one.to_dict()
            if hasattr(students_one, "to_dict")
            else vars(students_one)
        )
        if students_one
        else students_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_one": students_one},
    }
    return res


async def post_students(
    request: Request,
    db: Session,
    raw_data: schemas.PostStudents,
):
    email: str = raw_data.email
    password: str = raw_data.password

    record_to_be_added = {"email": email, "password": password}
    new_students = models.Students(**record_to_be_added)
    db.add(new_students)
    db.commit()
    db.refresh(new_students)
    students_inserted_record = new_students.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_inserted_record": students_inserted_record},
    }
    return res


async def put_students_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutStudentsId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.id == id))
    students_edited_record = query.first()

    if students_edited_record:
        for key, value in {"id": id, "email": email, "password": password}.items():
            setattr(students_edited_record, key, value)

        db.commit()

        db.refresh(students_edited_record)

        students_edited_record = (
            students_edited_record.to_dict()
            if hasattr(students_edited_record, "to_dict")
            else vars(students_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_edited_record": students_edited_record},
    }
    return res


async def put_newtable_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutNewtableId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    mobile: Union[int, float] = raw_data.mobile
    password: str = raw_data.password

    query = db.query(models.Newtable)
    query = query.filter(and_(models.Newtable.id == id))
    newtable_edited_record = query.first()

    if newtable_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "mobile": mobile,
            "password": password,
        }.items():
            setattr(newtable_edited_record, key, value)

        db.commit()

        db.refresh(newtable_edited_record)

        newtable_edited_record = (
            newtable_edited_record.to_dict()
            if hasattr(newtable_edited_record, "to_dict")
            else vars(newtable_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"newtable_edited_record": newtable_edited_record},
    }
    return res


async def delete_newtable_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Newtable)
    query = query.filter(and_(models.Newtable.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        newtable_deleted = record_to_delete.to_dict()
    else:
        newtable_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"newtable_deleted": newtable_deleted},
    }
    return res


async def delete_students_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        students_deleted = record_to_delete.to_dict()
    else:
        students_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_deleted": students_deleted},
    }
    return res


async def delete_shivam_auth_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ShivamAuth)
    query = query.filter(and_(models.ShivamAuth.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        shivam_auth_deleted = record_to_delete.to_dict()
    else:
        shivam_auth_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"shivam_auth_deleted": shivam_auth_deleted},
    }
    return res


async def get_mayson_request_logger(request: Request, db: Session):

    query = db.query(models.MaysonRequestLogger)

    mayson_request_logger_all = query.all()
    mayson_request_logger_all = (
        [new_data.to_dict() for new_data in mayson_request_logger_all]
        if mayson_request_logger_all
        else mayson_request_logger_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mayson_request_logger_all": mayson_request_logger_all},
    }
    return res


async def get_mayson_request_logger_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.MaysonRequestLogger)
    query = query.filter(and_(models.MaysonRequestLogger.id == id))

    mayson_request_logger_one = query.first()

    mayson_request_logger_one = (
        (
            mayson_request_logger_one.to_dict()
            if hasattr(mayson_request_logger_one, "to_dict")
            else vars(mayson_request_logger_one)
        )
        if mayson_request_logger_one
        else mayson_request_logger_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mayson_request_logger_one": mayson_request_logger_one},
    }
    return res


async def post_mayson_request_logger(
    request: Request,
    db: Session,
    raw_data: schemas.PostMaysonRequestLogger,
):
    ts_utc: datetime.time = raw_data.ts_utc
    method: str = raw_data.method
    path: str = raw_data.path
    status_code: Union[int, float] = raw_data.status_code
    duration_ms: float = raw_data.duration_ms
    client_ip: str = raw_data.client_ip
    user_agent: str = raw_data.user_agent
    content_length: Union[int, float] = raw_data.content_length
    style: str = raw_data.style
    message: str = raw_data.message
    query_params: str = raw_data.query_params

    record_to_be_added = {
        "path": path,
        "style": style,
        "method": method,
        "ts_utc": ts_utc,
        "message": message,
        "client_ip": client_ip,
        "user_agent": user_agent,
        "duration_ms": duration_ms,
        "status_code": status_code,
        "query_params": query_params,
        "content_length": content_length,
    }
    new_mayson_request_logger = models.MaysonRequestLogger(**record_to_be_added)
    db.add(new_mayson_request_logger)
    db.commit()
    db.refresh(new_mayson_request_logger)
    mayson_request_logger_inserted_record = new_mayson_request_logger.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "mayson_request_logger_inserted_record": mayson_request_logger_inserted_record
        },
    }
    return res


async def put_mayson_request_logger_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMaysonRequestLoggerId,
):
    id: Union[int, float] = raw_data.id
    ts_utc: datetime.time = raw_data.ts_utc
    method: str = raw_data.method
    path: str = raw_data.path
    status_code: Union[int, float] = raw_data.status_code
    duration_ms: float = raw_data.duration_ms
    client_ip: str = raw_data.client_ip
    user_agent: str = raw_data.user_agent
    content_length: Union[int, float] = raw_data.content_length
    style: str = raw_data.style
    message: str = raw_data.message
    query_params: str = raw_data.query_params

    query = db.query(models.MaysonRequestLogger)
    query = query.filter(and_(models.MaysonRequestLogger.id == id))
    mayson_request_logger_edited_record = query.first()

    if mayson_request_logger_edited_record:
        for key, value in {
            "id": id,
            "path": path,
            "style": style,
            "method": method,
            "ts_utc": ts_utc,
            "message": message,
            "client_ip": client_ip,
            "user_agent": user_agent,
            "duration_ms": duration_ms,
            "status_code": status_code,
            "query_params": query_params,
            "content_length": content_length,
        }.items():
            setattr(mayson_request_logger_edited_record, key, value)

        db.commit()

        db.refresh(mayson_request_logger_edited_record)

        mayson_request_logger_edited_record = (
            mayson_request_logger_edited_record.to_dict()
            if hasattr(mayson_request_logger_edited_record, "to_dict")
            else vars(mayson_request_logger_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "mayson_request_logger_edited_record": mayson_request_logger_edited_record
        },
    }
    return res


async def delete_mayson_request_logger_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.MaysonRequestLogger)
    query = query.filter(and_(models.MaysonRequestLogger.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        mayson_request_logger_deleted = record_to_delete.to_dict()
    else:
        mayson_request_logger_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mayson_request_logger_deleted": mayson_request_logger_deleted},
    }
    return res


async def delete_items_sold_item_id(
    request: Request, db: Session, item_id: Union[int, float]
):

    query = db.query(models.ItemsSold)
    query = query.filter(and_(models.ItemsSold.item_id == item_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        items_sold_deleted = record_to_delete.to_dict()
    else:
        items_sold_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"items_sold_deleted": items_sold_deleted},
    }
    return res


async def post_platform_auth_package_mayson_auth_2fa_email_verify(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuth2faEmailVerify,
):
    email: str = raw_data.email
    otp: str = raw_data.otp

    query = db.query(models.MaysonPlatformAuthOtp)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    latest_user = {}  # Creating new dict

    # update latest user

    try:
        latest_user = (
            db.query(models.MaysonPlatformAuthOtp)
            .order_by(models.MaysonPlatformAuthOtp.created_at.desc())
            .limit(1)
            .first()
        )

        latest_user = latest_user.to_dict() if latest_user else None
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    # http exception if otp not match

    try:
        if latest_user["otp"] != otp:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=f"Unauthorized. OTP Verification failed for user.",
            )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.MaysonPlatformAuthOtp)
    query = query.filter(and_(models.MaysonPlatformAuthOtp.email == email))

    user_otp = query.first()

    user_otp = (
        (user_otp.to_dict() if hasattr(user_otp, "to_dict") else vars(user_otp))
        if user_otp
        else user_otp
    )

    import jwt
    from datetime import timezone

    secret_key = """TdFgbqxGXCoM53XU3dWheKrAO79jTS5O90JLncOW_Cc="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 43200),
        "data": latest_user,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    res = {"status": 200, "message": "Login successful", "data": {"jwt": generated_jwt}}
    return res


async def get_mayson_platform_auth_otp(request: Request, db: Session):

    query = db.query(models.MaysonPlatformAuthOtp)

    mayson_platform_auth_otp_all = query.all()
    mayson_platform_auth_otp_all = (
        [new_data.to_dict() for new_data in mayson_platform_auth_otp_all]
        if mayson_platform_auth_otp_all
        else mayson_platform_auth_otp_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mayson_platform_auth_otp_all": mayson_platform_auth_otp_all},
    }
    return res


async def get_mayson_platform_auth_otp_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.MaysonPlatformAuthOtp)
    query = query.filter(and_(models.MaysonPlatformAuthOtp.id == id))

    mayson_platform_auth_otp_one = query.first()

    mayson_platform_auth_otp_one = (
        (
            mayson_platform_auth_otp_one.to_dict()
            if hasattr(mayson_platform_auth_otp_one, "to_dict")
            else vars(mayson_platform_auth_otp_one)
        )
        if mayson_platform_auth_otp_one
        else mayson_platform_auth_otp_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mayson_platform_auth_otp_one": mayson_platform_auth_otp_one},
    }
    return res


async def post_mayson_platform_auth_otp(
    request: Request,
    db: Session,
    raw_data: schemas.PostMaysonPlatformAuthOtp,
):
    email: str = raw_data.email
    otp: str = raw_data.otp
    validity: str = raw_data.validity
    created_at: datetime.datetime = raw_data.created_at

    record_to_be_added = {
        "otp": otp,
        "email": email,
        "validity": validity,
        "created_at": created_at,
    }
    new_mayson_platform_auth_otp = models.MaysonPlatformAuthOtp(**record_to_be_added)
    db.add(new_mayson_platform_auth_otp)
    db.commit()
    db.refresh(new_mayson_platform_auth_otp)
    mayson_platform_auth_otp_inserted_record = new_mayson_platform_auth_otp.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "mayson_platform_auth_otp_inserted_record": mayson_platform_auth_otp_inserted_record
        },
    }
    return res


async def put_mayson_platform_auth_otp_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMaysonPlatformAuthOtpId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    otp: str = raw_data.otp
    validity: str = raw_data.validity
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.MaysonPlatformAuthOtp)
    query = query.filter(and_(models.MaysonPlatformAuthOtp.id == id))
    mayson_platform_auth_otp_edited_record = query.first()

    if mayson_platform_auth_otp_edited_record:
        for key, value in {
            "id": id,
            "otp": otp,
            "email": email,
            "validity": validity,
            "created_at": created_at,
        }.items():
            setattr(mayson_platform_auth_otp_edited_record, key, value)

        db.commit()

        db.refresh(mayson_platform_auth_otp_edited_record)

        mayson_platform_auth_otp_edited_record = (
            mayson_platform_auth_otp_edited_record.to_dict()
            if hasattr(mayson_platform_auth_otp_edited_record, "to_dict")
            else vars(mayson_platform_auth_otp_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "mayson_platform_auth_otp_edited_record": mayson_platform_auth_otp_edited_record
        },
    }
    return res


async def delete_mayson_platform_auth_otp_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.MaysonPlatformAuthOtp)
    query = query.filter(and_(models.MaysonPlatformAuthOtp.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        mayson_platform_auth_otp_deleted = record_to_delete.to_dict()
    else:
        mayson_platform_auth_otp_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mayson_platform_auth_otp_deleted": mayson_platform_auth_otp_deleted},
    }
    return res


async def delete_emp1_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Emp1)
    query = query.filter(and_(models.Emp1.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        emp1_deleted = record_to_delete.to_dict()
    else:
        emp1_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"emp1_deleted": emp1_deleted},
    }
    return res


async def post_platform_auth_package_mayson_auth_2fa_email_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuth2faEmailLogin,
):
    email: str = raw_data.email
    email: str = raw_data.email

    query = db.query(models.MaysonPlatformAuthOtp)
    query = query.filter(and_(models.MaysonPlatformAuthOtp.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash = oneRecord["email"]
        password_valid = md5_crypt.verify(email, password_hash)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    random_otp = random.randint(int(100000), int(999999))

    record_to_be_added = {
        "otp": random_otp,
        "email": email,
        "validity": validity,
        "created_at": created_at,
    }
    new_mayson_platform_auth_otp = models.MaysonPlatformAuthOtp(**record_to_be_added)
    db.add(new_mayson_platform_auth_otp)
    db.commit()
    db.refresh(new_mayson_platform_auth_otp)
    post_user_otp = new_mayson_platform_auth_otp.to_dict()

    random_string = str(random_otp)

    email_body = "dear_user_code" + " " + random_string + " " + "end_user_code"

    msg = MIMEMultipart()
    msg["From"] = "abhigyan.pal@backstract.io"
    msg["To"] = raw_data.email
    msg["Subject"] = "Mayson User Registeration"
    jinja_env = Environment(
        loader=FileSystemLoader("templates"),
        autoescape=select_autoescape(["html", "xml"]),
    )
    template = jinja_env.get_template("otp.html")
    body = template.render(otp=random_string)
    msg.attach(MIMEText(body, "html"))
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login("abhigyan.pal@backstract.io", "oxwdkgqzafxcxmuw")
    server.sendmail("abhigyan.pal@backstract.io", raw_data.email, msg.as_string())
    server.quit()

    login_status = "OTP sent to email. Please verify login by going to /verify"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"login_status": login_status},
    }
    return res


async def put_products_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProductsId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    price: str = raw_data.price

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))
    products_edited_record = query.first()

    if products_edited_record:
        for key, value in {"id": id, "name": name, "price": price}.items():
            setattr(products_edited_record, key, value)

        db.commit()

        db.refresh(products_edited_record)

        products_edited_record = (
            products_edited_record.to_dict()
            if hasattr(products_edited_record, "to_dict")
            else vars(products_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_edited_record": products_edited_record},
    }
    return res


async def delete_products_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        products_deleted = record_to_delete.to_dict()
    else:
        products_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_deleted": products_deleted},
    }
    return res


async def get_abg_users(request: Request, db: Session):

    query = db.query(models.AbgUsers)

    abg_users_all = query.all()
    abg_users_all = (
        [new_data.to_dict() for new_data in abg_users_all]
        if abg_users_all
        else abg_users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"abg_users_all": abg_users_all},
    }
    return res


async def get_abg_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.AbgUsers)
    query = query.filter(and_(models.AbgUsers.id == id))

    abg_users_one = query.first()

    abg_users_one = (
        (
            abg_users_one.to_dict()
            if hasattr(abg_users_one, "to_dict")
            else vars(abg_users_one)
        )
        if abg_users_one
        else abg_users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"abg_users_one": abg_users_one},
    }
    return res


async def post_abg_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostAbgUsers,
):
    email: str = raw_data.email
    mobile: Union[int, float] = raw_data.mobile
    password: str = raw_data.password

    record_to_be_added = {"email": email, "mobile": mobile, "password": password}
    new_abg_users = models.AbgUsers(**record_to_be_added)
    db.add(new_abg_users)
    db.commit()
    db.refresh(new_abg_users)
    abg_users_inserted_record = new_abg_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"abg_users_inserted_record": abg_users_inserted_record},
    }
    return res


async def put_abg_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAbgUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    mobile: Union[int, float] = raw_data.mobile
    password: str = raw_data.password

    query = db.query(models.AbgUsers)
    query = query.filter(and_(models.AbgUsers.id == id))
    abg_users_edited_record = query.first()

    if abg_users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "mobile": mobile,
            "password": password,
        }.items():
            setattr(abg_users_edited_record, key, value)

        db.commit()

        db.refresh(abg_users_edited_record)

        abg_users_edited_record = (
            abg_users_edited_record.to_dict()
            if hasattr(abg_users_edited_record, "to_dict")
            else vars(abg_users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"abg_users_edited_record": abg_users_edited_record},
    }
    return res


async def delete_abg_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.AbgUsers)
    query = query.filter(and_(models.AbgUsers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        abg_users_deleted = record_to_delete.to_dict()
    else:
        abg_users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"abg_users_deleted": abg_users_deleted},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def post_platform_auth_package_mayson_auth_otp_email_verify(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthOtpEmailVerify,
):
    email: str = raw_data.email
    otp: str = raw_data.otp

    query = db.query(models.MaysonPlatformAuthOtp)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    latest_user = {}  # Creating new dict

    # update latest user

    try:
        latest_user = (
            db.query(models.MaysonPlatformAuthOtp)
            .order_by(models.MaysonPlatformAuthOtp.created_at.desc())
            .limit(1)
            .first()
        )

        latest_user = latest_user.to_dict() if latest_user else None
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    # http exception if otp not match

    try:
        if latest_user["otp"] != otp:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=f"Unauthorized. OTP Verification failed for user.",
            )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.MaysonPlatformAuthOtp)
    query = query.filter(and_(models.MaysonPlatformAuthOtp.email == email))

    user_otp = query.first()

    user_otp = (
        (user_otp.to_dict() if hasattr(user_otp, "to_dict") else vars(user_otp))
        if user_otp
        else user_otp
    )

    import jwt
    from datetime import timezone

    secret_key = """TdFgbqxGXCoM53XU3dWheKrAO79jTS5O90JLncOW_Cc="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 43200),
        "data": latest_user,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    res = {"status": 200, "message": "Login successful", "data": {"jwt": generated_jwt}}
    return res


async def delete_mayson_platform_auth_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.MaysonPlatformAuth)
    query = query.filter(and_(models.MaysonPlatformAuth.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        mayson_platform_auth_deleted = record_to_delete.to_dict()
    else:
        mayson_platform_auth_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mayson_platform_auth_deleted": mayson_platform_auth_deleted},
    }
    return res


async def post_platform_auth_package_mayson_auth_2fa_email_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuth2faEmailRegister,
):
    otp: str = raw_data.otp
    validity: str = raw_data.validity
    created_at: str = convert_to_datetime(raw_data.created_at)
    email: str = raw_data.email
    email: str = raw_data.email

    query = db.query(models.MaysonPlatformAuthOtp)
    query = query.filter(and_(models.MaysonPlatformAuthOtp.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(email)

    record_to_be_added = {
        "otp": otp,
        "email": encrypt_pass,
        "validity": validity,
        "created_at": created_at,
    }
    new_mayson_platform_auth_otp = models.MaysonPlatformAuthOtp(**record_to_be_added)
    db.add(new_mayson_platform_auth_otp)
    db.commit()
    db.refresh(new_mayson_platform_auth_otp)
    post_user_record = new_mayson_platform_auth_otp.to_dict()

    random_otp = random.randint(int(100000), int(999999))

    record_to_be_added = {
        "otp": random_otp,
        "email": email,
        "validity": validity,
        "created_at": created_at,
    }
    new_mayson_platform_auth_otp = models.MaysonPlatformAuthOtp(**record_to_be_added)
    db.add(new_mayson_platform_auth_otp)
    db.commit()
    db.refresh(new_mayson_platform_auth_otp)
    post_user_otp = new_mayson_platform_auth_otp.to_dict()

    random_string = str(random_otp)

    email_body = "dear_user_code" + " " + random_string + " " + "end_user_code"

    msg = MIMEMultipart()
    msg["From"] = "abhigyan.pal@backstract.io"
    msg["To"] = raw_data.email
    msg["Subject"] = "Mayson User Registeration"
    jinja_env = Environment(
        loader=FileSystemLoader("templates"),
        autoescape=select_autoescape(["html", "xml"]),
    )
    template = jinja_env.get_template("otp.html")
    body = template.render(otp=random_string)
    msg.attach(MIMEText(body, "html"))
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login("abhigyan.pal@backstract.io", "oxwdkgqzafxcxmuw")
    server.sendmail("abhigyan.pal@backstract.io", raw_data.email, msg.as_string())
    server.quit()

    res = {
        "status": 200,
        "message": "User registered successfully",
        "data": {
            "message": "OTP sent to email. Please visit /verify to confirm your login."
        },
    }
    return res
