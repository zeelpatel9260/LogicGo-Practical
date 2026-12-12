
# %%
SENTIMENT_MODEL = ("distilbert-base-uncased-finetuned-sst-2-english")
ASPECT_MODEL = "typeform/distilbert-base-uncased-mnli"
ASPECTS = ["Quality", "Delivery", "Pricing", "Support"]

# %%
from transformers import pipeline

sentiment_pipeline = pipeline("text-classification",model=SENTIMENT_MODEL)


# %%
aspect_pipeline = pipeline("zero-shot-classification",model=ASPECT_MODEL)

# %%
result = sentiment_pipeline("Food was divine but delivery took 2 hours",truncation=True)
result

# %%
def analyse_sentiment(text:str):
    result = sentiment_pipeline(text,truncation=True)[0]
    label = result['label'].upper()
    confidence = float(result['score'])
    
    if confidence < 0.75:
        sentiment = "NEUTRAL"
    else:
        sentiment = label
        
    return {
        "sentiment":sentiment,
        "confidence":round(confidence,4)
    }

# %%
analyse_sentiment("Food was divine but delivery took 2 hours")

# %%
result = aspect_pipeline("Food was divine but delivery took 2 hours",candidate_labels=ASPECTS)
result

# %%
def classify_aspect(text:str):
    result = aspect_pipeline(
        text,
        candidate_labels=ASPECTS
    )
    
    return {
        "aspect":result['labels'][0],
        "aspect_confidence":round(float(result['scores'][0]),4)
    }

# %%
classify_aspect("Food was divine but delivery took 2 hours")

# %%
from typing import Optional

# %%
def rating_mismatch(rating:Optional[int],sentiment:str):
    if rating is None:
        return {
            "rating_mismatch": False,
            "mismatch_reason": None
        }

    mismatch = (
        (rating >= 4 and sentiment == "NEGATIVE")
        or
        (rating <= 2 and sentiment == "POSITIVE")
    )

    if not mismatch:
        reason = None
    elif rating >= 4:
        reason = (
            f"High star rating ({rating}) conflicts "
            f"with {sentiment} sentiment"
        )
    else:
        reason = (
            f"Low star rating ({rating}) conflicts "
            f"with {sentiment} sentiment"
        )

    return {
        "rating_mismatch": mismatch,
        "mismatch_reason": reason
    }


# %%



