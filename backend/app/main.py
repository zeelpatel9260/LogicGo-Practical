from fastapi import FastAPI, HTTPException, status
from models.schemas import ProductCreate, ReviewCreate
from database import products,reviews
from pymongo.errors import DuplicateKeyError
from bson import ObjectId
from utils.Utils import analyse_sentiment,classify_aspect,rating_mismatch
app = FastAPI()

@app.post('/api/v1/products',status_code=status.HTTP_201_CREATED)
def create_product(product:ProductCreate):
    try:
        data = product.model_dump()
        
        result = products.insert_one(data)
            
        data["id"] = str(result.inserted_id)
        return {
            "message":"Product created successfully",
            "Product":product
        }
    except DuplicateKeyError:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                            detail="A product with SKU already exists")
    except Exception as e:
        return{
            "error":e
        }

@app.post("/api/v1/products/{id}/reviews",)
def create_review(id:str,review:ReviewCreate):
    if not ObjectId.is_valid(id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    
    product = products.find_one(
        {"_id": ObjectId(id)}
    )
    
    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    
    # product["_id"] = str(product["_id"])
    
    sentiment = analyse_sentiment(review.text)
    aspect = classify_aspect(review.text)
    mismatch = rating_mismatch(review.rating,review.text)
    
    review_document = {
        "product_id": id,
        "text": review.text,
        "rating": review.rating,
        "sentiment": sentiment["sentiment"],
        "confidence": sentiment["confidence"],
        "aspect": aspect["aspect"],
        "rating_mismatch": mismatch["rating_mismatch"],
    }
    
    result = reviews.insert_one(review_document)

    review_document["id"] = str(result.inserted_id)
    review_document.pop("_id")

    return review_document
    