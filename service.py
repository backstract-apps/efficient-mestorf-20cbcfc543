from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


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


async def get_tomes(request: Request, db: Session):

    query = db.query(models.Tomes)

    tomes_all = query.all()
    tomes_all = (
        [new_data.to_dict() for new_data in tomes_all] if tomes_all else tomes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tomes_all": tomes_all},
    }
    return res


async def get_tomes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Tomes)
    query = query.filter(and_(models.Tomes.id == id))

    tomes_one = query.first()

    tomes_one = (
        (tomes_one.to_dict() if hasattr(tomes_one, "to_dict") else vars(tomes_one))
        if tomes_one
        else tomes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tomes_one": tomes_one},
    }
    return res


async def post_tomes(
    request: Request,
    db: Session,
    raw_data: schemas.PostTomes,
):
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    sigil: str = raw_data.sigil
    color: str = raw_data.color
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "color": color,
        "sigil": sigil,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
    }
    new_tomes = models.Tomes(**record_to_be_added)
    db.add(new_tomes)
    db.commit()
    db.refresh(new_tomes)
    tomes_inserted_record = new_tomes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tomes_inserted_record": tomes_inserted_record},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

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

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res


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
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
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
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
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


async def get_quests(request: Request, db: Session):

    query = db.query(models.Quests)

    quests_all = query.all()
    quests_all = (
        [new_data.to_dict() for new_data in quests_all] if quests_all else quests_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"quests_all": quests_all},
    }
    return res


async def get_quests_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Quests)
    query = query.filter(and_(models.Quests.id == id))

    quests_one = query.first()

    quests_one = (
        (quests_one.to_dict() if hasattr(quests_one, "to_dict") else vars(quests_one))
        if quests_one
        else quests_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"quests_one": quests_one},
    }
    return res


async def post_quests(
    request: Request,
    db: Session,
    raw_data: schemas.PostQuests,
):
    tome_id: Union[int, float] = raw_data.tome_id
    title: str = raw_data.title
    priority: str = raw_data.priority
    status: str = raw_data.status
    due_date_dt: str = convert_to_datetime(raw_data.due_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "status": status,
        "tome_id": tome_id,
        "priority": priority,
        "due_date_dt": due_date_dt,
        "created_at_dt": created_at_dt,
    }
    new_quests = models.Quests(**record_to_be_added)
    db.add(new_quests)
    db.commit()
    db.refresh(new_quests)
    quests_inserted_record = new_quests.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"quests_inserted_record": quests_inserted_record},
    }
    return res


async def put_quests_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutQuestsId,
):
    id: Union[int, float] = raw_data.id
    tome_id: Union[int, float] = raw_data.tome_id
    title: str = raw_data.title
    priority: str = raw_data.priority
    status: str = raw_data.status
    due_date_dt: str = convert_to_datetime(raw_data.due_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Quests)
    query = query.filter(and_(models.Quests.id == id))
    quests_edited_record = query.first()

    if quests_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "status": status,
            "tome_id": tome_id,
            "priority": priority,
            "due_date_dt": due_date_dt,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(quests_edited_record, key, value)

        db.commit()

        db.refresh(quests_edited_record)

        quests_edited_record = (
            quests_edited_record.to_dict()
            if hasattr(quests_edited_record, "to_dict")
            else vars(quests_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"quests_edited_record": quests_edited_record},
    }
    return res


async def delete_quests_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Quests)
    query = query.filter(and_(models.Quests.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        quests_deleted = record_to_delete.to_dict()
    else:
        quests_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"quests_deleted": quests_deleted},
    }
    return res


async def get_app_settings(request: Request, db: Session):

    query = db.query(models.AppSettings)

    app_settings_all = query.all()
    app_settings_all = (
        [new_data.to_dict() for new_data in app_settings_all]
        if app_settings_all
        else app_settings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"app_settings_all": app_settings_all},
    }
    return res


async def get_app_settings_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.AppSettings)
    query = query.filter(and_(models.AppSettings.id == id))

    app_settings_one = query.first()

    app_settings_one = (
        (
            app_settings_one.to_dict()
            if hasattr(app_settings_one, "to_dict")
            else vars(app_settings_one)
        )
        if app_settings_one
        else app_settings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"app_settings_one": app_settings_one},
    }
    return res


async def post_app_settings(
    request: Request,
    db: Session,
    raw_data: schemas.PostAppSettings,
):
    user_id: Union[int, float] = raw_data.user_id
    ambient_sound: Union[int, float] = raw_data.ambient_sound
    display_density: str = raw_data.display_density
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "ambient_sound": ambient_sound,
        "created_at_dt": created_at_dt,
        "display_density": display_density,
    }
    new_app_settings = models.AppSettings(**record_to_be_added)
    db.add(new_app_settings)
    db.commit()
    db.refresh(new_app_settings)
    app_settings_inserted_record = new_app_settings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"app_settings_inserted_record": app_settings_inserted_record},
    }
    return res


async def put_app_settings_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAppSettingsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    ambient_sound: Union[int, float] = raw_data.ambient_sound
    display_density: str = raw_data.display_density
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.AppSettings)
    query = query.filter(and_(models.AppSettings.id == id))
    app_settings_edited_record = query.first()

    if app_settings_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "ambient_sound": ambient_sound,
            "created_at_dt": created_at_dt,
            "display_density": display_density,
        }.items():
            setattr(app_settings_edited_record, key, value)

        db.commit()

        db.refresh(app_settings_edited_record)

        app_settings_edited_record = (
            app_settings_edited_record.to_dict()
            if hasattr(app_settings_edited_record, "to_dict")
            else vars(app_settings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"app_settings_edited_record": app_settings_edited_record},
    }
    return res


async def delete_app_settings_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.AppSettings)
    query = query.filter(and_(models.AppSettings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        app_settings_deleted = record_to_delete.to_dict()
    else:
        app_settings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"app_settings_deleted": app_settings_deleted},
    }
    return res


async def put_tomes_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTomesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    sigil: str = raw_data.sigil
    color: str = raw_data.color
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Tomes)
    query = query.filter(and_(models.Tomes.id == id))
    tomes_edited_record = query.first()

    if tomes_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "color": color,
            "sigil": sigil,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(tomes_edited_record, key, value)

        db.commit()

        db.refresh(tomes_edited_record)

        tomes_edited_record = (
            tomes_edited_record.to_dict()
            if hasattr(tomes_edited_record, "to_dict")
            else vars(tomes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tomes_edited_record": tomes_edited_record},
    }
    return res


async def delete_tomes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Tomes)
    query = query.filter(and_(models.Tomes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tomes_deleted = record_to_delete.to_dict()
    else:
        tomes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tomes_deleted": tomes_deleted},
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
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJicnV0YWx3YXkyOUBnbWFpbC5jb20iLCAidXNlcl9pZCI6ICI5NTVjMWE0NzQxZDQ0NzBiODJlNGQzNzAyYTFiMGQ5NCIsICJvcmdfaWQiOiAiTkEiLCAic3RhdGUiOiAic2lnbnVwIiwgInJvbGVfbmFtZSI6ICJOQSIsICJyb2xlX2lkIjogIk5BIiwgInBsYW5faWQiOiAiMTE0IiwgImFjY291bnRfdmVyaWZpZWQiOiAiMSIsICJhY2NvdW50X3N0YXR1cyI6ICIwIiwgInVzZXJfbmFtZSI6ICJcdTA2NDVcdTA2MzVcdTA2MzdcdTA2NDFcdTA2NGEiLCAic2lnbnVwX3F1ZXN0aW9uIjogMCwgInRva2VuX2xpbWl0IjogbnVsbCwgInRva2VuX3R5cGUiOiAiYWNjZXNzIiwgImV4cCI6IDE3NzgyNDA0NzQsICJleHBpcnlfdGltZSI6IDE3NzgyNDA0NzR9Cc0bbO2Lbb54-j64DJavADIboHg3ZBD5eMwWdIcjCtLYP344sGL4jtGa6NVoUmwZS3TH3c9m2HZ5_nTG0QYAAQ",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_065601ef38b64c7898206d4cfff1b61e",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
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


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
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

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """S6mzq7TyVrTV3kLZYxLrmJrVk1cDuLU5wxZ2c4MoySg="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """S6mzq7TyVrTV3kLZYxLrmJrVk1cDuLU5wxZ2c4MoySg="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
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


async def get_platform_auth_package_mayson_sso_auth_me(request: Request, db: Session):

    # get auth header

    try:
        auth_header = request.headers.get("authorization").replace("Bearer ", "")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """S6mzq7TyVrTV3kLZYxLrmJrVk1cDuLU5wxZ2c4MoySg=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    # profile_data = user_profile["data"]

    try:
        profile_data = user_profile["data"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"user_profile": profile_data},
    }
    return res
