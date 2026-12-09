from typing import Optional
from fastapi import FastAPI, Depends, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, ConfigDict
from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.database import get_db
from app.models import Matkul

app = FastAPI(title="API KRS dengan PostgreSQL")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"]
)

class MatkulIn(BaseModel):
    kode: str = Field(pattern=r"^IF[0-9]{2}-[0-9]{5}$")
    nama: str = Field(min_length=3)
    sks: int = Field(ge=1, le=6)
    deskripsi: Optional[str] = None

class MatkulOut(MatkulIn):
    id: int
    model_config = ConfigDict(from_attributes=True)

@app.get("/matkul", response_model=list[MatkulOut])
def get_matkul(
    sks: Optional[int] = None,
    batas: int = 10,
    db: Session = Depends(get_db)
):
    query = select(Matkul)
    if sks is not None:
        query = query.where(Matkul.sks == sks)
    return db.scalars(
        query.order_by(Matkul.id).limit(batas)
    ).all()

@app.get("/matkul/{id}", response_model=MatkulOut)
def detail_matkul(id: int, db: Session = Depends(get_db)):
    data = db.get(Matkul, id)
    if data is None:
        raise HTTPException(404, "Mata kuliah tidak ditemukan")
    return data

@app.post("/matkul", response_model=MatkulOut, status_code=201)
def tambah_matkul(data: MatkulIn, db: Session = Depends(get_db)):
    baru = Matkul(**data.model_dump())
    db.add(baru)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Kode mata kuliah sudah ada")
    db.refresh(baru)
    return baru

@app.put("/matkul/{id}", response_model=MatkulOut)
def ubah_matkul(id: int, data: MatkulIn, db: Session = Depends(get_db)):
    lama = db.get(Matkul, id)
    if lama is None:
        raise HTTPException(404, "Mata kuliah tidak ditemukan")
    for key, value in data.model_dump().items():
        setattr(lama, key, value)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Kode mata kuliah sudah ada")
    db.refresh(lama)
    return lama

@app.delete("/matkul/{id}", status_code=204)
def hapus_matkul(id: int, db: Session = Depends(get_db)):
    data = db.get(Matkul, id)
    if data is None:
        raise HTTPException(404, "Mata kuliah tidak ditemukan")
    db.delete(data)
    db.commit()
    return Response(status_code=204)
