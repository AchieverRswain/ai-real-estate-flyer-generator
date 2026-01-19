# test_ai.py
from ai_text import enhance_text

print(
    enhance_text(
        property_type="Apartment",
        location="Andheri West, Mumbai",
        user_features=["Modern Kitchen", "Balcony", "Gym", "Security", "Parking"],
        category="Luxury"
    )
)

