from sqlalchemy.orm import Session
from ..models.user import User
from ..models.product import Product
from ..models.rental import Rental
from ..models.review import Review
from ..models.wallet import WalletTransaction
from datetime import date, datetime, timedelta
import uuid



PRODUCTS = [
    {
        "title": "Canon EOS 80D DSLR Camera",
        "description": "Professional DSLR camera with 18-55mm kit lens. Perfect for events, weddings, or travel photography. Comes with memory card and camera bag.",
        "category": "Electronics",
        "condition": "Excellent",
        "price_per_day": 350.0,
        "price_per_week": 1800.0,
        "deposit_amount": 5000.0,
        "special_conditions": "Please handle with care. No modification to settings. Return with all accessories.",
        "images": ["/uploads/canon_dslr.png"],
    },
    {
        "title": "Philips Air Fryer XXL (6.2L)",
        "description": "Large capacity air fryer, great for parties or big families. Can cook up to 1.4kg of fries at once. Barely used.",
        "category": "Kitchen",
        "condition": "Excellent",
        "price_per_day": 150.0,
        "price_per_week": 700.0,
        "deposit_amount": 1000.0,
        "images": ["/uploads/air_fryer.png"],
    },
    {
        "title": "Coleman 4-Person Camping Tent",
        "description": "Waterproof family camping tent with easy setup. Includes carrying bag, rain fly, and ground sheet. Used for 2 trips only.",
        "category": "Outdoor",
        "condition": "Good",
        "price_per_day": 200.0,
        "price_per_week": 1000.0,
        "price_per_month": 3000.0,
        "deposit_amount": 1500.0,
        "images": ["/uploads/camping_tent.png"],
    },
    {
        "title": "Bosch Professional Power Drill Set",
        "description": "Heavy-duty corded drill set with 20+ drill bits, screwdriver heads, and carrying case. Perfect for home renovation projects.",
        "category": "Tools",
        "condition": "Good",
        "price_per_day": 120.0,
        "price_per_week": 600.0,
        "deposit_amount": 800.0,
        "special_conditions": "Return all accessories. Damage beyond normal wear will be charged.",
        "images": ["/uploads/power_drill.png"],
    },
    {
        "title": "KitchenAid Stand Mixer (5Qt)",
        "description": "Iconic red KitchenAid stand mixer, 10-speed settings, comes with dough hook, whisk, and flat beater. Ideal for baking enthusiasts.",
        "category": "Kitchen",
        "condition": "Excellent",
        "price_per_day": 250.0,
        "price_per_week": 1200.0,
        "deposit_amount": 3000.0,
        "images": ["/uploads/kitchen_mixer.png"],
    },
    {
        "title": "Yamaha Acoustic Guitar",
        "description": "Beautiful acoustic guitar, great for beginners or casual playing. Has new strings. Includes a soft carrying case and a few picks.",
        "category": "Other",
        "condition": "Good",
        "price_per_day": 150.0,
        "price_per_week": 700.0,
        "deposit_amount": 2000.0,
        "images": ["/uploads/acoustic_guitar.png"],
    },
    {
        "title": "Trek Marlin 7 Mountain Bicycle",
        "description": "29-inch hardtail mountain bike, 21-speed Shimano gears, hydraulic disc brakes. Suitable for trails and city commuting. Helmet available on request.",
        "category": "Sports",
        "condition": "Good",
        "price_per_day": 180.0,
        "price_per_week": 900.0,
        "price_per_month": 2800.0,
        "deposit_amount": 2000.0,
        "images": ["/uploads/mountain_bike.png"],
    },
    {
        "title": "Prestige 10L Pressure Cooker",
        "description": "Large stainless steel pressure cooker, ideal for big batches, dal, biryani, or canning. Comes with spare gaskets.",
        "category": "Kitchen",
        "condition": "Good",
        "price_per_day": 80.0,
        "price_per_week": 400.0,
        "deposit_amount": 500.0,
        "images": ["https://upload.wikimedia.org/wikipedia/commons/5/58/Pressure_cooker.jpg"],
    },
    {
        "title": "Sony WH-1000XM4 Noise Cancelling Headphones",
        "description": "Industry-leading noise cancellation headphones with 30hr battery life. Perfect for travel or focused work sessions.",
        "category": "Electronics",
        "condition": "Excellent",
        "price_per_day": 200.0,
        "price_per_week": 900.0,
        "deposit_amount": 3000.0,
        "images": ["https://upload.wikimedia.org/wikipedia/commons/0/00/S%C5%82uchawki_referencyjne_K-701_firmy_AKG.jpg"],
    },
    {
        "title": "IKEA Foldable Study Desk",
        "description": "Clean white foldable desk, 120x60cm surface, easy assembly. Great for temporary home office setup or guests.",
        "category": "Furniture",
        "condition": "Good",
        "price_per_week": 400.0,
        "price_per_month": 1200.0,
        "deposit_amount": 500.0,
        "images": ["https://images.unsplash.com/photo-1518455027359-f3f8164ba6bd?auto=format&fit=crop&w=800&q=80"],
    },
    {
        "title": "Nikon 50mm f/1.8 Prime Lens",
        "description": "Fast prime lens great for portraits and low-light photography. Compatible with Nikon F-mount cameras. Excellent sharpness.",
        "category": "Electronics",
        "condition": "Excellent",
        "price_per_day": 200.0,
        "price_per_week": 950.0,
        "deposit_amount": 3500.0,
        "images": ["https://upload.wikimedia.org/wikipedia/commons/9/9b/Photographic_lenses_front_view.jpg"],
    },
    {
        "title": "Decathlon Folding Kayak Paddle",
        "description": "Lightweight aluminium folding paddle, ideal for kayaking trips. 220cm adjustable length. Compact for travel.",
        "category": "Sports",
        "condition": "Good",
        "price_per_day": 100.0,
        "price_per_week": 500.0,
        "deposit_amount": 700.0,
        "images": ["https://upload.wikimedia.org/wikipedia/commons/5/52/Raft_paddle.png"],
    },
    {
        "title": "Sharp 1080p Home Theater Projector",
        "description": "High brightness 1080p video projector for movie nights or presentations. Includes HDMI cable and remote control.",
        "category": "Electronics",
        "condition": "Excellent",
        "price_per_day": 400.0,
        "price_per_week": 2000.0,
        "deposit_amount": 6000.0,
        "images": ["https://upload.wikimedia.org/wikipedia/commons/d/d3/Projektor_PGD2870W_firmy_Sharp.jpg"],
    },
    {
        "title": "Pioneer DJ Mixer Controller",
        "description": "Professional 4-channel DJ mixer controller. Perfect for parties and events. Compatible with Rekordbox and Serato.",
        "category": "Electronics",
        "condition": "Good",
        "price_per_day": 800.0,
        "price_per_week": 4000.0,
        "deposit_amount": 10000.0,
        "images": ["https://upload.wikimedia.org/wikipedia/commons/2/29/DJ_Mixer.JPG"],
    },
    {
        "title": "12ft Aluminum Extension Ladder",
        "description": "Heavy-duty 12-foot aluminum step/extension ladder. Essential for painting, cleaning gutters, or home repairs.",
        "category": "Tools",
        "condition": "Good",
        "price_per_day": 150.0,
        "price_per_week": 700.0,
        "deposit_amount": 1500.0,
        "images": ["https://upload.wikimedia.org/wikipedia/commons/2/28/Ladder.webp"],
    },
]

USERS = [
    {"name": "Priya Sharma", "email": "priya.sharma@example.com", "location": "Andheri West, Mumbai"},
    {"name": "Rahul Verma", "email": "rahul.verma@example.com", "location": "Koramangala, Bangalore"},
    {"name": "Anita Nair", "email": "anita.nair@example.com", "location": "South Extension, New Delhi"},
]


def seed(db: Session):
    # Guard on products, not users — demo-login creates users before seeding happens
    if db.query(Product).count() > 0:
        return  # Already seeded

    users = []
    for u in USERS:
        user = User(name=u["name"], email=u["email"], location=u["location"], wallet_balance=2000.0)
        db.add(user)
        users.append(user)
    db.flush()

    for i, p in enumerate(PRODUCTS):
        owner = users[i % len(users)]
        product = Product(
            owner_id=owner.id,
            **p,
        )
        db.add(product)
    db.flush()

    # One sample completed rental with review
    product = db.query(Product).first()
    renter = users[1]
    owner = users[0]
    rental = Rental(
        product_id=product.id,
        renter_id=renter.id,
        owner_id=owner.id,
        start_date=date.today() - timedelta(days=14),
        end_date=date.today() - timedelta(days=7),
        status="completed",
        total_amount=2450.0,
        deposit_amount=float(product.deposit_amount),
        rental_agreement_accepted=True,
    )
    db.add(rental)
    db.flush()

    review = Review(
        product_id=product.id,
        rental_id=rental.id,
        reviewer_id=renter.id,
        reviewee_id=owner.id,
        rating=5,
        comment="Absolutely fantastic experience! The camera was in perfect condition and the owner was very helpful.",
        review_type="product_owner",
    )
    db.add(review)
    db.commit()
    print("Database seeded with sample data.")
