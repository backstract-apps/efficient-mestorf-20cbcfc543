from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Tomes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    sigil: Optional[str]=None
    color: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadTomes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    sigil: Optional[str]=None
    color: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Quests(BaseModel):
    tome_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    priority: Optional[str]=None
    status: Optional[str]=None
    due_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadQuests(BaseModel):
    tome_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    priority: Optional[str]=None
    status: Optional[str]=None
    due_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class AppSettings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    ambient_sound: Optional[Union[int, float]]=None
    display_density: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadAppSettings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    ambient_sound: Optional[Union[int, float]]=None
    display_density: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostTomes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    sigil: Optional[str]=None
    color: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostQuests(BaseModel):
    tome_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    priority: Optional[str]=None
    status: Optional[str]=None
    due_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutQuestsId(BaseModel):
    id: Union[int, float] = Field(...)
    tome_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    priority: Optional[str]=None
    status: Optional[str]=None
    due_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAppSettings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    ambient_sound: Optional[Union[int, float]]=None
    display_density: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAppSettingsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    ambient_sound: Optional[Union[int, float]]=None
    display_density: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTomesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    sigil: Optional[str]=None
    color: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTomesIdQueryParams(BaseModel):
    """Query parameter validation for get_tomes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetQuestsIdQueryParams(BaseModel):
    """Query parameter validation for get_quests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteQuestsIdQueryParams(BaseModel):
    """Query parameter validation for delete_quests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAppSettingsIdQueryParams(BaseModel):
    """Query parameter validation for get_app_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAppSettingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_app_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTomesIdQueryParams(BaseModel):
    """Query parameter validation for delete_tomes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
