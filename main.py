from fastapi import FastAPI
import redis.asyncio as redis
from models import DocumentData

app = FastAPI()
redis_client = redis.Redis(host='redis', port=6379, decode_responses=True)


def validate_data(data: DocumentData) -> bool:
        from datetime import datetime

        
        mrz2 = data.mrz.split('\n')[1].split('RUS')
        doc_num, birth_actual = mrz2

        # birth date
        birth_actual = birth_actual[:6]

        date_string = data.birth_date
        format_pattern = r'%d.%m.%Y'
        date_object = datetime.strptime(date_string, format_pattern)

        formated_date = date_object.strftime(r'%Y%m%d')
        birth_date_expected = formated_date[2:]

        # print(birth_date_expected, birth_actual, birth_date_expected == birth_actual)

        if birth_date_expected != birth_actual:
            return False

        # doc number

        doc_num = doc_num[:-1]

        ddoc_num = data.doc_number
        ddoc_num_edited = ddoc_num[:3] + ddoc_num[5:]

        # print(doc_num, ddoc_num_edited, doc_num == ddoc_num_edited)

        return True if doc_num == ddoc_num_edited else False


@app.post("/")
async def read_root(data: DocumentData):
    doc_key = f"result:{data.doc_number}"

    cached = await redis_client.get(doc_key)
    if cached is not None:
        return {"result": cached == "true"}

    is_valid = validate_data(data)

    await redis_client.setex(doc_key, 3600, str(is_valid).lower())

    return {"result": is_valid}

# test_data = {
#     "birth_date": "22.08.1947",
#     "doc_number": "0525 185673",
#     "mrz": "PNRUS<<IVANOV<<IVAN<<IVANOVICH<<<<<<<<<<<<<<\n0521856730RUS7708220M4510220<<<<<<<<<<<<<<44"
# }
# print("Тест:", validate_data(DocumentData(**test_data)))