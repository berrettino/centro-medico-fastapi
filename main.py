from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
from database import SessionLocal, MedicoDB, PrenotazioneDB, PazienteDB
from models import RichiestaPrenotazione

app = FastAPI(title="Gestionale Sanitario")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

@app.get("/medici")
def leggi_medici(db: Session = Depends(get_db)):
    lista = db.query(MedicoDB).all()
    if not lista:
        medici_iniziali = [
            MedicoDB(nome="Dott. Rossi", specializzazione="Cardiologia", prezzo=120.0),
            MedicoDB(nome="Dott.ssa Bianchi", specializzazione="Dermatologia", prezzo=90.0),
            MedicoDB(nome="Dott. Verdi", specializzazione="Ortopedia", prezzo=100.0)
        ]
        db.add_all(medici_iniziali)
        db.commit()
        lista = db.query(MedicoDB).all()
    return lista

@app.post("/prenota")
def prenota(r: RichiestaPrenotazione, db: Session = Depends(get_db)):
    paziente = db.query(PazienteDB).filter(PazienteDB.codice_fiscale == r.codice_fiscale).first()
    if not paziente:
        paziente = PazienteDB(nome=r.nome_paziente, codice_fiscale=r.codice_fiscale)
        db.add(paziente)
        db.commit()
        db.refresh(paziente)
    
    nuova_p = PrenotazioneDB(paziente_id=paziente.id, medico_id=r.medico_id, data_ora="2026-01-08 10:00")
    db.add(nuova_p)
    db.commit()
    return {"status": "successo", "paziente": paziente.nome}

@app.get("/lista-prenotazioni")
def lista_prenotazioni(db: Session = Depends(get_db)):
    return db.query(PrenotazioneDB).all()