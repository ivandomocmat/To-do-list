from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import random 

app = FastAPI(title="LOTR Quotes")

sitater = {
    1: "1. Believe you can and you're halfway there.",
    2: "2. Do what you can, with what you have, where you are.",
    3: "3. Success is not final, failure is not fatal: it is the courage to continue that counts.",
    4: "4. Dream big. Start small. Act now.",
    5: "5. Push yourself, because no one else is going to do it for you.",
    6: "6. Difficult roads often lead to beautiful destinations.",
    7: "7. Your only limit is your mind.",
    8: "8. Stay positive, work hard, make it happen.",
    9: "9. Small steps every day lead to big results.",
    10:"10. Don't wait for opportunity. Create it.",
    11:"11. I’m not the one who needs the city — the city needs me"
}

class Quote(BaseModel):
    quote: str 

@app.get("/sitat", response_model=Quote)
def sitat():
    id = random.randint(1,len(sitater))
    return {"quote": sitater[id]}

@app.post("/sitat")
def add_sitat(data: Quote):
    new_id= len (sitater) + 1
    sitater[new_id]=data.quote
    return{
        "message":"Nytt sitat opprettet", 
        "id": new_id
    }

# uvicorn sitat:app