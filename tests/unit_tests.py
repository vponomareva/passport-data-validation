from models.models import DocumentData
from main import validate_data


def test_validate_data():
    data = {
        "birth_date": "22.08.1977",
        "doc_number": "0525 185673",
        "mrz": "PNRUS<<IVANOV<<IVAN<<IVANOVICH<<<<<<<<<<<<<<\n"
        "0521856730RUS7708220M4510220<<<<<<<<<<<<<<44"
    }
    assert validate_data(DocumentData(**data))


def test_hash():
    data = {
        "birth_date": "22.08.1977",
        "doc_number": "0525 185673",
        "mrz": "PNRUS<<IVANOV<<IVAN<<IVANOVICH<<<<<<<<<<<<<<\n"
        "0521856730RUS7708220M4510220<<<<<<<<<<<<<<44"
    }
    hash1 = validate_data(DocumentData(**data))
    hash2 = validate_data(DocumentData(**data))
    assert hash1 == hash2
