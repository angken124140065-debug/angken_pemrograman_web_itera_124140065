from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database import engine
from app.models import Matkul

with Session(engine) as db:
    data = db.scalar(
        select(Matkul).where(Matkul.kode == "IF25-22030")
    )

    if data is None:
        baru = Matkul(
            kode="IF25-22030",
            nama="Kecerdasan Buatan",
            sks=3
        )
        db.add(baru)
        db.commit()
        print("Mata kuliah berhasil ditambahkan")
    else:
        print("Mata kuliah sudah tersimpan di database")
