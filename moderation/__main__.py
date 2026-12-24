from moderation.engine import moderate
for text in ["Hello there","Buy now, free money","I will hurt you"]:
 d=moderate(text);print({"text":text,"label":d.label,"score":d.score,"action":d.action,"signals":d.signals})
