from dataclasses import dataclass
@dataclass
class Decision:
    label:str; score:float; action:str; signals:list[str]
RULES={"harassment":["you are worthless","go die","idiot"],"threat":["i will hurt you","kill you"],"spam":["buy now","free money","click this link"]}
def moderate(text:str,review_threshold:float=.35)->Decision:
    normalized=" ".join(text.lower().split());signals=[];score=0.0;label="allowed"
    if not normalized:return Decision("empty",0.0,"review",["empty-input"])
    for category,phrases in RULES.items():
        hits=[p for p in phrases if p in normalized]
        if hits:label=category;signals.extend(f"{category}:{p}" for p in hits);score=max(score,min(.95,.55+.15*(len(hits)-1)))
    action="block" if label=="threat" else "review" if score>=review_threshold else "allow"
    return Decision(label,round(score,2),action,signals)
