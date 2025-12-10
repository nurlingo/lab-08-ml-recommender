from fastapi import APIRouter, HTTPException
from app.schemas import ItemCreate, ItemUpdate, ItemRead

router = APIRouter()

# In-memory storage
ITEMS = []
NEXT_ID = 1

@router.post("", response_model=ItemRead, status_code=201)
def create_item(item: ItemCreate):
    raise NotImplementedError

@router.get("", response_model=list[ItemRead])
def list_items():
    raise NotImplementedError

@router.get("/{item_id}", response_model=ItemRead)
def get_item(item_id: int):
    raise NotImplementedError

@router.put("/{item_id}", response_model=ItemRead)
def update_item(item_id: int, item: ItemUpdate):
    raise NotImplementedError

@router.delete("/{item_id}", status_code=204)
def delete_item(item_id: int):
    raise NotImplementedError

