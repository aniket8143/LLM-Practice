from fastapi import FastAPI, HTTPException, status, Depends
from pydantic import BaseModel, Field, model_validator

import sqlite3
from contextlib import asynccontextmanager

# ---- Models ----
DB_PATH = "parts.db"
PART_NUMBER_PATTERN = r"^[A-Z]\d{3}$"   # e.g. A100: one capital letter + 3 digits

# ---- Database ----
def init_db(conn: sqlite3.Connection) -> None:
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS parts (
            part_number TEXT PRIMARY KEY,
            name        TEXT NOT NULL,
            category    TEXT NOT NULL,
            cost        REAL NOT NULL CHECK (cost > 0)
        )
        """
    )
    conn.commit()

def get_db():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()

@asynccontextmanager
async def lifespan(app: FastAPI):
    conn = sqlite3.connect(DB_PATH)
    init_db(conn)
    conn.close()
    yield


app = FastAPI(title="Parts API",lifespan=lifespan)


class PartCreate(BaseModel):
    part_number: str = Field(pattern=PART_NUMBER_PATTERN)
    name: str = Field(min_length=1 , max_length=100)
    category: str = Field(min_length=1 , max_length=50)
    cost: float = Field(gt=0, le=10000)

class PartOut(BaseModel):
    part_number: str
    name: str
    category: str
    cost: float

class PartUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    category: str | None = Field(default=None, min_length=1)
    cost: float | None = Field(default=None, gt=0)

    @model_validator(mode="after")
    def reject_null_updates(self) -> "PartUpdate":
        for field_name in self.model_fields_set:
            if getattr(self, field_name) is None:
                raise ValueError(f"{field_name} cannot be null")
        return self

    


PARTS = {
    "A100": {"part_number": "A100", "name": "Hex bolt M8", "category": "fasteners", "cost": 0.25},
    "A101": {"part_number": "A101", "name": "Hex nut M8", "category": "fasteners", "cost": 0.10},
    "B200": {"part_number": "B200", "name": "Ball bearing 6204", "category": "bearings", "cost": 4.50},
    "C300": {"part_number": "C300", "name": "O-ring 20mm", "category": "seals", "cost": 0.60},
}

@app.get("/")
def read_root():
    return {"message": "Parts API is running"}

@app.get("/parts/{part_number}", response_model=PartOut)
def get_part(part_number: str, db: sqlite3.Connection = Depends(get_db)):
    row = db.execute(
        "SELECT * FROM parts WHERE part_number = ?", (part_number.upper(),)
    ).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail=f"Part {part_number} not found")
    return dict(row)

@app.get("/parts", response_model=list[PartOut])
def list_parts(category: str | None = None, db: sqlite3.Connection = Depends(get_db)):
    if category:
        rows = db.execute(
            "SELECT * FROM parts WHERE lower(category) = ? ORDER BY part_number",
            (category.lower(),),
        ).fetchall()
    else:
        rows = db.execute("SELECT * FROM parts ORDER BY part_number").fetchall()
    return [dict(r) for r in rows]


@app.post("/parts", response_model=PartOut, status_code=status.HTTP_201_CREATED)
def create_part(part: PartCreate, db: sqlite3.Connection = Depends(get_db)):
    try:
        db.execute(
            "INSERT INTO parts (part_number, name, category, cost) VALUES (?, ?, ?, ?)",
            (part.part_number, part.name, part.category, part.cost),
        )
        db.commit()
    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Part {part.part_number} already exists",
        )
    return part.model_dump()


@app.put("/parts/{part_number}", response_model=PartOut)
def update_part(
    part_number: str, part: PartUpdate, db: sqlite3.Connection = Depends(get_db)
):
    updates = part.model_dump(exclude_unset=True)

    if not updates:
        raise HTTPException(status_code=400, detail="No fields provided to update")
    part_number = part_number.upper()
    assignments = ", ".join(f"{field} = ?" for field in updates)
    cur = db.execute(
        f"UPDATE parts SET {assignments} WHERE part_number = ?",
        [*updates.values(), part_number],
    )
    db.commit()
    if cur.rowcount == 0:
        raise HTTPException(status_code=404, detail=f"Part {part_number} not found")
    row = db.execute(
        "SELECT * FROM parts WHERE part_number = ?", (part_number,)
    ).fetchone()
    return dict(row)


@app.delete("/parts/{part_number}", status_code=status.HTTP_204_NO_CONTENT)
def delete_part(part_number: str, db: sqlite3.Connection = Depends(get_db)):
    cur = db.execute("DELETE FROM parts WHERE part_number = ?", (part_number.upper(),))
    db.commit()
    if cur.rowcount == 0:
        raise HTTPException(status_code=404, detail=f"Part {part_number} not found")