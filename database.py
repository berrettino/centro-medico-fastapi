from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///./sanita.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class MedicoDB(Base):
    __tablename__ = "medici"
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String)
    specializzazione = Column(String)
    prezzo = Column(Float)

class PazienteDB(Base):
    __tablename__ = "pazienti"
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String)
    codice_fiscale = Column(String, unique=True)

class PrenotazioneDB(Base):
    __tablename__ = "prenotazioni"
    id = Column(Integer, primary_key=True, index=True)
    paziente_id = Column(Integer, ForeignKey("pazienti.id"))
    medico_id = Column(Integer, ForeignKey("medici.id"))
    data_ora = Column(String)

Base.metadata.create_all(bind=engine)