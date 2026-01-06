from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def post_users(db: Session, raw_data: schemas.PostUsers):
    username: str = raw_data.username
    email: str = raw_data.email
    password: str = raw_data.password
    updated_at: str = convert_to_datetime(raw_data.updated_at)
    age: int = raw_data.age
    file_data: str = raw_data.file_data
    created_at: str = convert_to_datetime(raw_data.created_at)
    is_active: str = raw_data.is_active
    description: str = raw_data.description
    rating: str = raw_data.rating
    reference_id: str = raw_data.reference_id

    record_to_be_added = {
        "age": age,
        "email": email,
        "rating": rating,
        "password": password,
        "username": username,
        "file_data": file_data,
        "is_active": is_active,
        "created_at": created_at,
        "updated_at": updated_at,
        "description": description,
        "reference_id": reference_id,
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


async def post_contact_submissions(
    db: Session, raw_data: schemas.PostContactSubmissions
):
    name: str = raw_data.name
    email: str = raw_data.email
    subject: str = raw_data.subject
    message: str = raw_data.message
    submitted_at: datetime.datetime = raw_data.submitted_at

    record_to_be_added = {
        "name": name,
        "email": email,
        "message": message,
        "subject": subject,
        "submitted_at": submitted_at,
    }
    new_contact_submissions = models.ContactSubmissions(**record_to_be_added)
    db.add(new_contact_submissions)
    db.commit()
    db.refresh(new_contact_submissions)
    contact_submissions_inserted_record = new_contact_submissions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "contact_submissions_inserted_record": contact_submissions_inserted_record
        },
    }
    return res
