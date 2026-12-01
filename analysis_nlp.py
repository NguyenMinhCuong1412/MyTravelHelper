"""Local English NLP pipelines for MyTravelHelper."""
import re
from functools import lru_cache
from transformers import pipeline

MODELS = {
    "sentiment": ("text-classification", "cardiffnlp/twitter-roberta-base-sentiment-latest"),
    "nli": ("zero-shot-classification", "typeform/mobilebert-uncased-mnli"),
    "ner": ("token-classification", "dslim/distilbert-NER"),
}
REVISIONS = {'typeform/mobilebert-uncased-mnli': '7bde1575aeaec3819a2ed901a35f114faf4a5318', 'dslim/distilbert-NER': 'dfa2838a127384aabb82ed7719e16dab84c42a2a', 'cardiffnlp/twitter-roberta-base-sentiment-latest': '3216a57f2a0d9c45a2e6c20157c20c49fb4bf9c7'}
ASPECTS = {
    "price": "price prices pricing cost costs costly expensive cheap affordable overpriced rate rates",
    "service": "service staff receptionist reception waiter waiters waitress check-in",
    "rooms": "room rooms bed beds bathroom suite bedroom bedding",
    "food": "food meal meals breakfast lunch dinner buffet cuisine restaurant dishes",
}
TOPICS = ["food and dining", "accommodation", "price and value", "transportation", "customer service"]
INTENTS = ["finding a hotel", "booking a tour", "asking for directions", "other travel assistance"]
DATE = re.compile(
    r"\b(?:today|tonight|tomorrow(?: morning| afternoon| evening)?|"
    r"(?:(?:next|this) )?(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday|weekend)|"
    r"\d{4}-\d{2}-\d{2}|(?:January|February|March|April|May|June|July|August|September|October|November|December)"
    r" \d{1,2}(?:st|nd|rd|th)?(?:,? \d{4})?|(?:[01]?\d|2[0-3]):[0-5]\d(?:\s?[ap]m)?|"
    r"(?:1[0-2]|[1-9])\s?[ap]m)\b", re.I
)


@lru_cache(maxsize=3)
def load_model(key):
    task, repo = MODELS[key]
    options = {"aggregation_strategy": "simple"} if key == "ner" else {}
    model = pipeline(task, model=repo, revision=REVISIONS[repo], device=-1, **options)
    model.tokenizer.model_max_length = 512
    return model


def validate(text):
    text = text.strip()
    if not text or len(text) > 1500:
        raise ValueError("Nhập từ 1 đến 1.500 ký tự tiếng Anh.")
    return text


def mood(text):
    result = load_model("sentiment")(validate(text), truncation=True, max_length=512)[0]
    return {"label": result["label"].lower(), "score": round(result["score"], 3)}


def aspects(text):
    fragments = re.split(r"[.!?;\n]+|\s*\b(?:but|whereas|although|however|while|and)\b\s*", validate(text), flags=re.I)
    rows = []
    for fragment in filter(None, (f.strip(" ,") for f in fragments)):
        words = set(re.findall(r"[a-z-]+", fragment.lower()))
        matches = [a for a, terms in ASPECTS.items() if words.intersection(terms.split())]
        if matches:
            result = mood(fragment)
            rows.extend({"aspect": a, "evidence": fragment, **result} for a in matches)
    return rows


def topics(text, threshold=0.50):
    result = load_model("nli")(validate(text), TOPICS, multi_label=True,
                               hypothesis_template="This review discusses {}.")
    return [{"topic": label, "score": round(score, 3)}
            for label, score in zip(result["labels"], result["scores"]) if score >= threshold]


def request_analysis(text):
    text = validate(text)
    prediction = load_model("nli")(text, INTENTS, multi_label=False,
                                   hypothesis_template="The traveler is interested in {}.")
    entities = []
    for item in load_model("ner")(text):
        start, end = item["start"], item["end"]
        entities.append({"type": item["entity_group"], "text": text[start:end],
                         "start": start, "end": end, "source": "NER"})
    for match in DATE.finditer(text):
        entities.append({"type": "TIME", "text": match.group(), "start": match.start(),
                         "end": match.end(), "source": "rule"})
    return {"intent": prediction["labels"][0], "score": round(prediction["scores"][0], 3),
            "entities": sorted(entities, key=lambda item: item["start"])}


REVIEW = "The room was spotless, but the breakfast was awful. The staff were helpful. The price was too high."
REQUEST = "Please find a hotel in Paris for next Friday."
