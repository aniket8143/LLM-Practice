from fastapi import FastAPI, HTTPException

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

@app.get("/parts/{part_number}")
def get_part(part_number: str):
    part = PARTS.get(part_number.upper())
    if part is None:
        raise HTTPException(status_code=404, detail=f"Part {part_number} not found")
    return part

@app.get("/parts")
def list_parts(category: str | None = None):
    parts = list(PARTS.values())
    if category:
        parts = [p for p in parts if p["category"] == category.lower()]
    return parts