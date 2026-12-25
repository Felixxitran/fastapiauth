from typing import Annotated 
from FastApi import APIRouter, Depends, Query, status 
from sqlAlchemy.orm import Session

router = APIRouter(prefix = "/note",tags = ["notes"])


@router.post("",responseModel= NoteRead,status_code = HTTP_201_CREATED)
def create_node(data:NoteCreate,db:DB):
    