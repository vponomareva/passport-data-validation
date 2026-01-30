from pydantic import BaseModel, Field

class DocumentData(BaseModel):
    birth_date: str = Field(..., pattern=r'^\d{2}.\d{2}.\d{4}$')
    doc_number: str = Field(..., pattern=r'^\d{4} \d{6}$')
    mrz: str = Field(..., min_length=89, max_length=89)