from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database import engine
from app.models import Matkul

with Session(engine) as db:
    query = select(Matkul).where(
        Matkul.sks == 3
    ).order_by(Matkul.nama)

    hasil = db.scalars(query).all()

    for m in hasil:
        print(m.kode, "-", m.nama, "-", m.sks, "SKS")
