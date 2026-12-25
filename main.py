import os

text = "Sorry, I dropped your call to update my firmware—apparently even routers need a dramatic exit."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text)
print(text)





