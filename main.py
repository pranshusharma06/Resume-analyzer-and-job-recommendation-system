
from fastapi import FastAPI, UploadFile, File, HTTPException
from pathlib import Path
import shutil
import uuid
from combine_extraction import extract_resume
from text_preprocessing import preprocess_text
from database.db import (
    create_candidate,
    get_connection,
    create_tables,
    save_candidate_skills
   
    
)

create_tables()
from database.skill_extraction import identify_skills
from database.db import (
    create_tables,
    save_candidate_skills,
    save_unidentified_skills
)

from database.skill_extraction import identify_skills

# Initialize FastAPI application
app = FastAPI(
    title="Resume Analyser",
    description="An AI-powered Resume Analysis System",
    version="1.0"
)

# Create uploads directory
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

# Supported file formats
ALLOWED_EXTENSIONS = { ".pdf", ".docx", ".doc", ".txt",
    ".jpg", ".jpeg", ".png"}

# Maximum file size: 5 MB
MAX_FILE_SIZE = 5 * 1024 * 1024


# Home route
@app.get("/")
async def home():
    return {
        "message": "Welcome to Resume Analyser API",
        "status": "Running"
    }


# Resume upload route
@app.post("/upload")
async def upload_resume(file: UploadFile = File(...)):

    # Check if filename exists
    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="No file selected"
        )

    # Extract file extension
    extension = Path(file.filename).suffix.lower()

    # Validate file format
    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file format. Upload PDF, DOCX, DOC, TXT, JPG, JPEG or PNG."
        )

    # Generate unique filename
    unique_filename = f"{uuid.uuid4().hex}{extension}"
    file_path = UPLOAD_DIR / unique_filename

    # Save uploaded file
    try:
        file_size = 0

        with file_path.open("wb") as buffer:
            while chunk := await file.read(1024 * 1024):

                file_size += len(chunk)

                # Check file size
                if file_size > MAX_FILE_SIZE:
                    raise HTTPException(
                        status_code=413,
                        detail="File size exceeds 5 MB limit"
                    )

                buffer.write(chunk)

    except HTTPException:
        if file_path.exists():
            file_path.unlink()
        raise

    finally:
        await file.close()
       # Extract text from the uploaded resume
    try:
        extracted_text = extract_resume(file_path)

        if not extracted_text:
            raise HTTPException(
                status_code=500,
                detail="Failed to extract text from the resume"
            )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
                status_code=500,
                detail=f"Text extraction failed: {str(e)}"
            )
    # Preprocess extracted resume text
    cleaned_text = preprocess_text(extracted_text) 
    # Make sure database tables exist
    create_tables()

    # Identify skills
    matched_skills, unidentified_skills = identify_skills(
        cleaned_text
   )
    candidate_id = create_candidate()  # Generate a unique candidate ID
    # Save matched skills
    save_candidate_skills(
        candidate_id,
        matched_skills
)

    # Save unidentified skills
    save_unidentified_skills(
        candidate_id,
        unidentified_skills
)

    print("Matched Skills:", matched_skills)
    print("Unidentified Skills:", unidentified_skills)
   

    
    
    
    return {
        "message": "Resume uploaded successfully",
        "original_filename": file.filename,
        "saved_filename": unique_filename,
        "file_format": extension,
        "file_size": file_size,
        "saved_location": str(file_path),
        "extracted_text": extracted_text,
        "preprocessed_text": cleaned_text

    }
