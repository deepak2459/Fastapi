from fastapi import FastAPI,HTTPException
from schema import Postcreate
 

app = FastAPI()

textpost = {
    1: {"name": "hello", "tittle": "this is new post"},
    2: {"name": "tech_guru", "tittle": "Top 10 AI trends in 2026"},
    3: {"name": "travel_bug", "tittle": "My solo trip to Kyoto"},
    4: {"name": "foodie_shares", "tittle": "The ultimate sourdough recipe"},
    5: {"name": "fitness_freak", "tittle": "5-minute morning stretch routine"},
    6: {"name": "bookworm_99", "tittle": "Why you should read sci-fi this year"},
    7: {"name": "crypto_king", "tittle": "Understanding Web3 basics"},
    8: {"name": "nature_lover", "tittle": "Hidden hiking trails in Oregon"},
    9: {"name": "cinephile", "tittle": "Reviewing the latest indie thriller"},
    10: {"name": "gamer_zone", "tittle": "Speedrunning my favorite retro game"},
} 

 


@app.get("/post")
def getpost(limit:int = None):
    if limit:
        return list(textpost.values())[:limit]
     
    return textpost 



@app.get("/post/{id}")
def getpost(id:int):
    if id not in textpost:
        raise HTTPException(status_code=404,detail="post not found")
   
    return textpost.get(id)
    
@app.post("/post")
def create_post(post:Postcreate)->Postcreate:
    newpost = {"name":post.name,"tittle":post.tittle}
    textpost[max(textpost.keys())+1] = newpost
    return newpost
