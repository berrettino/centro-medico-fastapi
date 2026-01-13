from pydantic import BaseModel

class RichiestaPrenotazione(BaseModel):
    nome_paziente: str
    codice_fiscale: str
    medico_id: int

class Medico(BaseModel):
    id: int
    nome: str
    specializzazione: str
    prezzo: float

    class Config:
        from_attributes = True