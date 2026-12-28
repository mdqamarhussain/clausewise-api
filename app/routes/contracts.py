from fastapi import APIRouter, UploadFile, File, HTTPException
import os
import uuid
from config import ALLOWED_EXTENSIONS, MAX_FILE_SIZE_MB, UPLOAD_DIR
from service.document_parser import extract_text
from models import Contract
from database import contracts_collection

router = APIRouter(
    prefix="/contracts",
    tags=["Contracts"],
)

@router.post("/upload")
async def upload_contract(
    file: UploadFile = File(...)
):
    """
    Upload a PDF or TXT contract for analysis.
    """
    ext = os.path.splitext(file.filename)[1].lower()

    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
        status_code=400,
        detail="File type not allowed"
    )
    
    content = await file.read()

    size_mb = len(content) / (1024 * 1024)

    if size_mb > MAX_FILE_SIZE_MB:
        raise HTTPException(
            status_code=400,
            detail="File size exceeds the maximum limit of 10 MB"
        )
    
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    unique_name = f"{uuid.uuid4().hex}{ext}"

    file_path = os.path.join(UPLOAD_DIR, unique_name)

    with open(file_path, "wb") as f:
        f.write(content)

    parsed = extract_text(file_path)
    

    # contract_data = Contract(
    #     filename=unique_name,
    #     original_name=file.filename,
    #     text_content=parsed["text"] if isinstance(parsed, dict) else parsed,
    #     page_count=int(parsed["page_count"]) if isinstance(parsed, dict) else len(parsed.splitlines()),
    #     word_count=int(parsed["word_count"]) if isinstance(parsed, dict) else len(parsed.split()),
    # )

    contract_data = Contract(
        filename=unique_name,
        original_name=file.filename,
        text_content=parsed["text"],
        page_count=parsed["page_count"],
        word_count=parsed["word_count"],
    )
    
    # Convert model into dictionary
    doc = contract_data.model_dump(exclude={"id"})

    # Insert into MongoDB
    result = contracts_collection.insert_one(doc)

    # Assign generated ID
    contract_data.id = str(result.inserted_id)

    return {
        "message": "File uploaded and processed successfully",
        "contract": contract_data.model_dump(),
        "id"    : contract_data.id
    }
    
    
@router.get("/")
async def list_contracts():
    """
    List all uploaded contracts.
    """
    contracts = []
    for doc in contracts_collection.find({}, {"text_content": 0}):
        contract = Contract(**doc)
        contract.id = str(doc["_id"])
        contracts.append(
            contract.model_dump(exclude={"text_content"})
        )
    
    return {"contracts": contracts}

@router.get("/{contract_id}")
async def get_contract(contract_id: str):
    """
    Retrieve a specific contract by its ID.
    """
    from bson import ObjectId
    
    if not ObjectId.is_valid(contract_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid contract ID"
        )
    
    doc = contracts_collection.find_one({"_id": ObjectId(contract_id)})
    if not doc:
        raise HTTPException(status_code=404, detail="Contract not found")
    
    contract = Contract(**doc)
    contract.id = str(doc["_id"])
    
    return {"contract": contract.model_dump()}