from sqlalchemy.orm import Session
from app.database import engine
from app.models import Matkul

with Session(engine) as db:
    baru = Matkul(
        kode="IF25-22031",
        nama="Sistem Operasi",
        sks=3
    )
    db.add(baru)
    print("Data ditambahkan ke session")
