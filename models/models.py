from pydantic import BaseModel, ConfigDict, Field
import hashlib
import json


class DocumentData(BaseModel):
    birth_date: str = Field(..., pattern=r'^\d{2}.\d{2}.\d{4}$')
    doc_number: str = Field(..., pattern=r'^\d{4} \d{6}$')
    mrz: str = Field(..., min_length=89, max_length=89)

    model_config = ConfigDict(frozen=True)
    
    def get_hash(self) -> str:
        data_dict = self.model_dump()
        data_str = json.dumps(data_dict, sort_keys=True)

        return hashlib.sha256(data_str.encode()).hexdigest()
