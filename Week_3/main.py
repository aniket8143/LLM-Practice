from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

# ---- Models ----
PART_NUMBER_PATTERN = r"^[A-Z]\d{3}$"   # e.g. A100: one capital letter + 3 digits


class PartCreate(BaseModel):
    part_number: str = Field(pattern=PART_NUMBER_PATTERN)
    name: str = Field(min_length=1 , max_length=100)
    category: str = Field(min_length=1 , max_length=50)
    price: float = Field(ge=1, le = 100)
class PartOut(BaseModel):
    part_number: str
    name: str
    category: str
    price: float


    

app = FastAPI(title="Parts API")

PARTS = {
    "A100": {"part_number": "A100", "name": "Hex bolt M8", "category": "fasteners", "price": 0.25},
    "A101": {"part_number": "A101", "name": "Hex nut M8", "category": "fasteners", "price": 0.10},
    "B200": {"part_number": "B200", "name": "Ball bearing 6204", "category": "bearings", "price": 4.50},
    "C300": {"part_number": "C300", "name": "O-ring 20mm", "category": "seals", "price": 0.60},
}

@app.get("/")
def read_root():
    return {"message": "Parts API is running"}

@app.get("/parts/{part_number}", response_model=PartOut)
def get_part(part_number: str):
    part = PARTS.get(part_number.upper())
    if part is None:
        raise HTTPException(status_code=404, detail=f"Part {part_number} not found")
    return part

@app.get("/parts", response_model=list[PartOut])
def list_parts(category: str | None = None):
    parts = list(PARTS.values())
    if category:
        parts = [p for p in parts if p["category"] == category.lower()]
    return parts


@app.post("/parts", response_model=PartOut, status_code=status.HTTP_201_CREATED)
def create_part(part: PartCreate):
    if part.part_number in PARTS:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Part {part.part_number} already exists",
        )
    PARTS[part.part_number] = part.model_dump()
    return PARTS[part.part_number]