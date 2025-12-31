from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse
from bson import ObjectId
from app.database import notes_collection

router = APIRouter()

@router.get("/")
async def read_notes(request: Request):
    docs = notes_collection.find({})
    notes = []

    for doc in docs:
        notes.append({
            "id": str(doc["_id"]),
            "note": doc["note"]
        })

    return request.app.templates.TemplateResponse(
        "index.html",
        {"request": request, "notes": notes}
    )

@router.post("/add")
async def add_note(note: str = Form(...)):
    notes_collection.insert_one({"note": note})
    return RedirectResponse("/", status_code=303)

@router.post("/delete/{note_id}")
async def delete_note(note_id: str):
    notes_collection.delete_one({"_id": ObjectId(note_id)})
    return RedirectResponse("/", status_code=303)

@router.post("/update/{note_id}")
async def update_note(note_id: str, note: str = Form(...)):
    notes_collection.update_one(
        {"_id": ObjectId(note_id)},
        {"$set": {"note": note}}
    )
    return RedirectResponse("/", status_code=303)
