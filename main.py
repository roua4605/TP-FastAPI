from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
from models import Item, Etudiant

app = FastAPI()

Base.metadata.create_all(bind=engine)

# Dependency باش نستعمل DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ------------------ ITEMS ------------------

@app.get("/items")
def read_items(db: Session = Depends(get_db)):
    return db.query(Item).all()

@app.post("/items")
def create_item(name: str, db: Session = Depends(get_db)):
    item = Item(name=name)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@app.delete("/items/{item_id}")
def delete_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(Item).filter(Item.id == item_id).first()
    if item:
        db.delete(item)
        db.commit()
        return {"message": "Item deleted"}
    return {"error": "Item not found"}
# ------------------ ETUDIANTS ------------------

@app.get("/etudiants")
def read_etudiants(db: Session = Depends(get_db)):
    return db.query(Etudiant).all()

@app.post("/etudiants")
def create_etudiant(nom: str, prenom: str, ville: str, specialite: str, db: Session = Depends(get_db)):
    etudiant = Etudiant(nom=nom, prenom=prenom, ville=ville, specialite=specialite)
    db.add(etudiant)
    db.commit()
    db.refresh(etudiant)
    return etudiant

@app.delete("/etudiants/{etudiant_id}")
def delete_etudiant(etudiant_id: int, db: Session = Depends(get_db)):
    etudiant = db.query(Etudiant).filter(Etudiant.id == etudiant_id).first()
    if etudiant:
        db.delete(etudiant)
        db.commit()
        return {"message": "Etudiant deleted"}
    return {"error": "Etudiant not found"}