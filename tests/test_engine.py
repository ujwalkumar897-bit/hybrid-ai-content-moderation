from moderation.engine import moderate
def test_safe_text_allowed():assert moderate("Good morning").action=="allow"
def test_threat_blocked():assert moderate("I will hurt you").action=="block"
def test_empty_review():assert moderate(" ").action=="review"
