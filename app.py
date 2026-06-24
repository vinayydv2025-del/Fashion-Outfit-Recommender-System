import streamlit as st
import pandas as pd
import os
from PIL import Image
import pillow_avif

# Load dataset
outfits = pd.read_csv("outfits.csv")
products = pd.read_csv("products.csv")

st.set_page_config(page_title="Fashion Outfit Recommender System")

st.title("👔 Fashion Outfit Recommender System")

st.markdown("""
Get personalized outfit recommendations based on:

- Gender
- Occasion
- Natural Language Queries

Example:
- I am a female attending a wedding
- I am a male going to an office meeting
- Suggest a vacation outfit
""")

st.write("Describe your occasion and gender")

query = st.text_input(
    "Example: I am a female attending a wedding"
)

if st.button("Get Recommendation"):

    query = query.lower()

    # Gender Detection
    detected_gender = None

    if any(word in query for word in ["female", "woman", "women", "girl", "lady"]):
        detected_gender = "women"

    elif any(word in query for word in ["male", "man", "men", "boy"]):
        detected_gender = "men"

    # Occasion Detection
    occasion_map = {
        "wedding": ["wedding", "marriage", "bride", "groom"],
        "party": ["party", "birthday", "club"],
        "office": ["office", "meeting", "interview", "work"],
        "casual": ["casual", "daily"],
        "vacation": ["vacation", "trip", "travel", "holiday", "beach"],
        "sports": ["sports", "gym", "running", "workout"],
        "winter": ["winter", "cold"],
        "festive": ["festival", "festive", "celebration", "diwali"]
    }

    detected_occasion = None

    for occasion, keywords in occasion_map.items():
        for keyword in keywords:
            if keyword in query:
                detected_occasion = occasion
                break

        if detected_occasion:
            break

    if detected_occasion is None:
        st.error("Could not understand the occasion.")
        st.stop()

    matches = outfits[
        outfits["occasion"].str.lower() == detected_occasion
    ]

    if detected_gender:
        matches = matches[
            matches["gender"].str.lower() == detected_gender
        ]

    if len(matches) == 0:
        st.warning("No matching outfit found.")
        st.stop()

    st.success(
        f"Detected Occasion: {detected_occasion} | Gender: {detected_gender}"
    )

    top_matches = matches.head(3)

    for idx, (_, outfit) in enumerate(top_matches.iterrows(), start=1):

        st.subheader(f"Recommendation #{idx}")

        hero_name = outfit["hero"]
        clean_name = hero_name.split("(")[0].strip()

        product_match = products[
            products["name"].str.contains(
                clean_name,
                case=False,
                na=False
            )
        ]

        if len(product_match) > 0:

            image_path = product_match.iloc[0]["image"]

            if os.path.exists(image_path):

                try:
                    img = Image.open(image_path)
                    st.image(img, width=350)

                except Exception:
                    st.info("Image preview unavailable")

            else:
                st.warning("Image file not found")

        st.markdown(f"### 🎨 Theme: {outfit['theme']}")

        st.markdown(f"**👗 Hero Item:** {outfit['hero']}")
        st.markdown(f"**👠 Footwear:** {outfit['footwear']}")
        st.markdown(f"**💎 Accessory:** {outfit['accessory_1']}")

        st.markdown("### 💡 Why this outfit?")
        st.info(outfit["stylist_rationale"])

        st.divider()
    