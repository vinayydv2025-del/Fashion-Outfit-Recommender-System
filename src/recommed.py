import pandas as pd

outfits = pd.read_csv("outfits.csv")

query = input("Describe what you need: ").lower()
detected_gender = None

query_words = query.lower()

if any(word in query_words for word in ["female", "woman", "women", "girl", "lady"]):
    detected_gender = "women"

elif any(word in query_words for word in ["male", "man", "men", "boy", "gentleman"]):
    detected_gender = "men"

occasion_map = {
    "wedding": ["wedding", "marriage", "bride", "groom"],
    "party": ["party", "night out", "club", "birthday"],
    "office": ["office", "meeting", "interview", "formal", "work"],
    "casual": ["casual", "everyday", "daily"],
    "vacation": ["vacation", "beach", "trip", "travel", "holiday"],
    "sports": ["sports", "gym", "running", "workout"],
    "winter": ["winter", "cold", "jacket"],
    "festive": ["festival", "festive", "diwali", "celebration"]
}

detected_occasion = None

for occasion, keywords in occasion_map.items():
    for keyword in keywords:
        if keyword in query:
            detected_occasion = occasion
            break
    if detected_occasion:
        break

if not detected_occasion:
    print("Could not understand the occasion.")
    exit()

matches = outfits[
    outfits["occasion"].str.lower() == detected_occasion
]
if detected_gender:
    matches = matches[
        matches["gender"].str.lower() == detected_gender
    ]

if len(matches) > 0:
    print(f"\nDetected Occasion: {detected_occasion}")
    print(f"Detected Gender: {detected_gender}")
    print("\nTOP RECOMMENDATIONS")
    print("=" * 60)
    top_matches = matches.head(3)

    for idx, (_, outfit) in enumerate(top_matches.iterrows(), start=1):

        print(f"\nRecommendation #{idx}")
        print("-" * 40)

        print("Theme:", outfit["theme"])
        print("Hero:", outfit["hero"])
        print("Footwear:", outfit["footwear"])
        print("Accessory:", outfit["accessory_1"])

        print("\nReason:")
        print(outfit["stylist_rationale"])

else:
    print("No outfit found.")
   