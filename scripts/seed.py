"""
Database seed — real healthcare products across all categories
Run after containers are up:
  docker exec healthcart_backend python scripts/seed.py
Or locally:
  cd backend && python ../scripts/seed.py
"""
import sys, os, re
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backend"))

from app.database import SessionLocal, engine, Base
from app.models.models import User, Product, UserRole, ProductCategory
from app.services.auth_service import hash_password


def slugify(name):
    s = name.lower().strip()
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"[\s_-]+", "-", s)
    return s


USERS = [
    dict(full_name="Admin User",    email="admin@healthcart.com",
         password_hash=hash_password("Admin@123"),  role=UserRole.admin,
         phone="+91-9000000001", is_active=True),
    dict(full_name="Ravi Kumar",    email="ravi@example.com",
         password_hash=hash_password("User@1234"),  role=UserRole.customer,
         phone="+91-9876543210", is_active=True),
    dict(full_name="Priya Sharma",  email="priya@example.com",
         password_hash=hash_password("User@1234"),  role=UserRole.customer,
         phone="+91-9876543211", is_active=True),
    dict(full_name="Arjun Singh",   email="arjun@example.com",
         password_hash=hash_password("User@1234"),  role=UserRole.customer,
         phone="+91-9876543212", is_active=True),
]

PRODUCTS = [
    # ── Vitamins & Supplements ────────────────────────────────
    dict(name="Vitamin C 1000mg Tablets", brand="Limcee",
         category=ProductCategory.vitamins_supplements,
         description="Chewable Vitamin C for daily immunity support. 1000mg per tablet with rose hip extract.",
         dosage="1 tablet daily after meals", price=199, mrp=250, discount_pct=20,
         stock=150, unit="60 tablets",
         image_url="https://placehold.co/300x300/e8f5e9/1b5e20?text=Vitamin+C",
         tags=["immunity","vitamin-c","antioxidant"]),

    dict(name="Vitamin D3 2000IU Softgels", brand="HealthVit",
         category=ProductCategory.vitamins_supplements,
         description="Supports calcium absorption and bone strength. Each softgel contains 2000 IU of D3.",
         dosage="1 softgel daily with meal", price=349, mrp=449, discount_pct=22,
         stock=100, unit="60 softgels",
         image_url="https://placehold.co/300x300/fff3e0/e65100?text=Vitamin+D3",
         tags=["bones","vitamin-d","calcium"]),

    dict(name="Omega-3 Fish Oil 1000mg", brand="Carbamide Forte",
         category=ProductCategory.vitamins_supplements,
         description="High-potency omega-3 with EPA and DHA for heart and brain health.",
         dosage="1-2 capsules daily with meals", price=549, mrp=699, discount_pct=21,
         stock=80, unit="60 capsules",
         image_url="https://placehold.co/300x300/e3f2fd/0d47a1?text=Omega+3",
         tags=["heart","brain","omega3"]),

    dict(name="Multivitamin Men 50+ Complete", brand="Centrum",
         category=ProductCategory.vitamins_supplements,
         description="30+ nutrients formulated for men above 50. Supports energy, immunity and heart health.",
         dosage="1 tablet daily with breakfast", price=649, mrp=799, discount_pct=18,
         stock=60, unit="30 tablets",
         image_url="https://placehold.co/300x300/f3e5f5/4a148c?text=Multivitamin",
         tags=["multivitamin","men","senior"]),

    dict(name="Biotin 10000mcg Hair Tablets", brand="TrueBasics",
         category=ProductCategory.vitamins_supplements,
         description="High-strength biotin for hair growth, nail strength and skin health.",
         dosage="1 tablet daily", price=449, mrp=599, discount_pct=25,
         stock=120, unit="30 tablets",
         image_url="https://placehold.co/300x300/fce4ec/880e4f?text=Biotin",
         tags=["hair","nails","biotin"]),

    dict(name="Iron + Folic Acid 150mg", brand="Feronia-XT",
         category=ProductCategory.vitamins_supplements,
         description="Iron supplement with folic acid for anaemia prevention and energy.",
         dosage="1 tablet daily after dinner", price=129, mrp=160, discount_pct=19,
         stock=200, unit="30 tablets",
         image_url="https://placehold.co/300x300/ffebee/b71c1c?text=Iron+Folic",
         tags=["iron","anaemia","folic-acid"]),

    dict(name="Zinc 50mg Immune Support", brand="NOW Foods",
         category=ProductCategory.vitamins_supplements,
         description="Zinc gluconate for immune function, wound healing and testosterone support.",
         dosage="1 tablet daily with food", price=299, mrp=380, discount_pct=21,
         stock=90, unit="60 tablets",
         image_url="https://placehold.co/300x300/e8f5e9/1b5e20?text=Zinc",
         tags=["zinc","immunity","testosterone"]),

    # ── OTC Medicines ─────────────────────────────────────────
    dict(name="Paracetamol 500mg Strip", brand="Crocin Advance",
         category=ProductCategory.otc_medicines,
         description="Fast-acting fever and pain relief. Trusted paracetamol 500mg formulation.",
         dosage="1-2 tablets every 4-6 hours. Max 8 tablets per day.", price=25, mrp=30, discount_pct=17,
         stock=500, unit="15 tablets",
         image_url="https://placehold.co/300x300/e8eaf6/1a237e?text=Paracetamol",
         tags=["fever","headache","pain-relief"]),

    dict(name="Cetirizine 10mg Antihistamine", brand="Zyrtec",
         category=ProductCategory.otc_medicines,
         description="Non-drowsy allergy relief for sneezing, runny nose, hives and itchy eyes.",
         dosage="1 tablet once daily", price=49, mrp=65, discount_pct=25,
         stock=300, unit="10 tablets",
         image_url="https://placehold.co/300x300/f9fbe7/558b2f?text=Cetirizine",
         tags=["allergy","antihistamine","sneezing"]),

    dict(name="Antacid Gel Double Strength", brand="Digene",
         category=ProductCategory.otc_medicines,
         description="Fast-acting antacid for acidity, heartburn, bloating and gas relief.",
         dosage="2 tsp (10ml) after meals and at bedtime", price=89, mrp=110, discount_pct=19,
         stock=250, unit="200ml bottle",
         image_url="https://placehold.co/300x300/e0f7fa/006064?text=Antacid",
         tags=["acidity","heartburn","digestion"]),

    dict(name="ORS Sachets Orange Flavour", brand="Electral",
         category=ProductCategory.otc_medicines,
         description="Oral rehydration salts for dehydration due to diarrhoea, vomiting and heat.",
         dosage="Dissolve 1 sachet in 200ml water. Drink slowly.", price=35, mrp=45, discount_pct=22,
         stock=400, unit="Pack of 5 sachets",
         image_url="https://placehold.co/300x300/fff8e1/f57f17?text=ORS",
         tags=["dehydration","diarrhoea","electrolytes"]),

    dict(name="Cough Syrup Tulsi Honey Ginger", brand="Dabur Honitus",
         category=ProductCategory.otc_medicines,
         description="Natural cough and cold relief with tulsi, honey, ginger and mulethi.",
         dosage="2 tsp (10ml) 3 times daily after meals", price=115, mrp=145, discount_pct=20,
         stock=180, unit="150ml bottle",
         image_url="https://placehold.co/300x300/f1f8e9/33691e?text=Cough+Syrup",
         tags=["cough","cold","tulsi"]),

    dict(name="Ibuprofen 400mg Pain Relief", brand="Brufen",
         category=ProductCategory.otc_medicines,
         description="NSAID for pain, inflammation and fever. Effective for headache, toothache and muscle pain.",
         dosage="1 tablet 3 times daily after food", price=38, mrp=50, discount_pct=24,
         stock=350, unit="10 tablets",
         image_url="https://placehold.co/300x300/fce4ec/880e4f?text=Ibuprofen",
         tags=["pain-relief","anti-inflammatory","fever"]),

    # ── Medical Devices ───────────────────────────────────────
    dict(name="Digital Thermometer Flexible Tip", brand="Omron",
         category=ProductCategory.medical_devices,
         description="Fast 60-second fever reading. Flexible tip for comfort. Memory recall of last reading. Waterproof.",
         price=299, mrp=399, discount_pct=25, stock=75, unit="1 piece",
         image_url="https://placehold.co/300x300/e0f2f1/004d40?text=Thermometer",
         tags=["thermometer","fever","temperature"]),

    dict(name="Blood Pressure Monitor Automatic", brand="Omron HEM-7120",
         category=ProductCategory.medical_devices,
         description="Clinically validated upper arm BP monitor. Stores 60 readings. IntelliSense technology.",
         price=1999, mrp=2499, discount_pct=20, stock=40, unit="1 unit with cuff and adapter",
         image_url="https://placehold.co/300x300/e8eaf6/1a237e?text=BP+Monitor",
         tags=["blood-pressure","bp","heart","hypertension"]),

    dict(name="Fingertip Pulse Oximeter OLED", brand="Dr. Trust",
         category=ProductCategory.medical_devices,
         description="Measures SpO2 oxygen saturation and pulse rate in 10 seconds. OLED display.",
         price=899, mrp=1199, discount_pct=25, stock=55, unit="1 piece with lanyard",
         image_url="https://placehold.co/300x300/fce4ec/880e4f?text=Oximeter",
         tags=["oxygen","spo2","pulse","monitoring"]),

    dict(name="Nebulizer Compressor Machine", brand="Philips",
         category=ProductCategory.medical_devices,
         description="For asthma and respiratory conditions. Efficient drug delivery with low residue.",
         price=2499, mrp=3199, discount_pct=21, stock=25, unit="1 unit with accessories",
         image_url="https://placehold.co/300x300/e3f2fd/0d47a1?text=Nebulizer",
         tags=["nebulizer","asthma","respiratory"]),

    dict(name="Knee Support Brace Medium", brand="Tynor",
         category=ProductCategory.medical_devices,
         description="Provides firm support for knee injuries, arthritis and post-surgery recovery.",
         price=399, mrp=550, discount_pct=27, stock=60, unit="1 piece (medium)",
         image_url="https://placehold.co/300x300/f9fbe7/33691e?text=Knee+Brace",
         tags=["knee","support","arthritis","ortho"]),

    # ── Diabetes Care ─────────────────────────────────────────
    dict(name="Blood Glucose Monitor Starter Kit", brand="Accu-Chek Active",
         category=ProductCategory.diabetes_care,
         description="Easy-to-use glucometer with 10 free test strips. Large display. No coding required.",
         price=749, mrp=999, discount_pct=25, stock=35, unit="Kit: meter + 10 strips + lancets",
         image_url="https://placehold.co/300x300/fff3e0/bf360c?text=Glucometer",
         tags=["diabetes","blood-sugar","glucose","monitoring"]),

    dict(name="Glucose Test Strips 50 Pack", brand="Accu-Chek Active",
         category=ProductCategory.diabetes_care,
         description="Compatible with Accu-Chek Active glucometer. Accurate results in 5 seconds.",
         price=599, mrp=749, discount_pct=20, stock=100, unit="50 strips",
         image_url="https://placehold.co/300x300/fff3e0/e65100?text=Test+Strips",
         tags=["diabetes","test-strips","glucose"]),

    dict(name="Diabetic Foot Cream 100g", brand="Dr. Foot",
         category=ProductCategory.diabetes_care,
         description="Moisturising cream for dry, cracked diabetic feet. Urea 25% formula.",
         price=249, mrp=320, discount_pct=22, stock=80, unit="100g tube",
         image_url="https://placehold.co/300x300/f9fbe7/558b2f?text=Foot+Cream",
         tags=["diabetes","foot-care","moisturiser"]),

    dict(name="Insulin Syringe 1ml 100 Units", brand="BD Ultra-Fine",
         category=ProductCategory.diabetes_care,
         description="Ultra-fine 31G needle for virtually painless insulin injections.",
         price=299, mrp=380, discount_pct=21, stock=200, unit="Pack of 10 syringes",
         image_url="https://placehold.co/300x300/e8eaf6/283593?text=Insulin+Syringe",
         tags=["insulin","diabetes","syringe","injection"]),

    # ── Personal Care ─────────────────────────────────────────
    dict(name="Hand Sanitizer 500ml Pump", brand="Dettol",
         category=ProductCategory.personal_care,
         description="99.9% germ kill. Moisturising formula with aloe vera. No water needed.",
         price=199, mrp=249, discount_pct=20, stock=300, unit="500ml pump bottle",
         image_url="https://placehold.co/300x300/e0f7fa/006064?text=Sanitizer",
         tags=["sanitizer","hygiene","germ-kill"]),

    dict(name="Antiseptic Liquid Concentrate", brand="Savlon",
         category=ProductCategory.personal_care,
         description="Multi-purpose antiseptic for wounds, cuts, abrasions and general household hygiene.",
         price=149, mrp=180, discount_pct=17, stock=220, unit="500ml bottle",
         image_url="https://placehold.co/300x300/e8f5e9/1b5e20?text=Antiseptic",
         tags=["antiseptic","wound","hygiene"]),

    dict(name="N95 Face Mask 10-Pack", brand="3M 9502+",
         category=ProductCategory.personal_care,
         description="NIOSH approved N95 respirator. 95% filtration of airborne particles. Adjustable nose clip.",
         price=499, mrp=599, discount_pct=16, stock=150, unit="Pack of 10 masks",
         image_url="https://placehold.co/300x300/eceff1/37474f?text=N95+Mask",
         tags=["mask","n95","protection","respiratory"]),

    dict(name="Glucose D Energy Drink Powder", brand="Dabur",
         category=ProductCategory.personal_care,
         description="Instant energy with glucose and vitamin C. Orange flavour. Hydration and stamina.",
         price=89, mrp=110, discount_pct=19, stock=180, unit="500g tin",
         image_url="https://placehold.co/300x300/fff8e1/f57f17?text=Glucose+D",
         tags=["energy","glucose","vitamin-c","hydration"]),

    # ── Baby Care ─────────────────────────────────────────────
    dict(name="Baby Massage Oil 200ml", brand="Johnson's Baby",
         category=ProductCategory.baby_care,
         description="Clinically proven mild. Nourishes baby skin with minerals and natural ingredients.",
         price=189, mrp=230, discount_pct=17, stock=130, unit="200ml bottle",
         image_url="https://placehold.co/300x300/fff8e1/f9a825?text=Baby+Oil",
         tags=["baby","massage","skin-care"]),

    dict(name="Infant Multivitamin Drops 30ml", brand="Polybion",
         category=ProductCategory.baby_care,
         description="B-complex vitamins for infants 0-12 months. Supports growth and development.",
         dosage="0.6ml daily as directed by paediatrician", price=159, mrp=199, discount_pct=20,
         stock=85, unit="30ml dropper bottle",
         image_url="https://placehold.co/300x300/fce4ec/880e4f?text=Baby+Vitamins",
         tags=["baby","vitamins","infant","growth"]),

    dict(name="Baby Nasal Aspirator Electric", brand="Fridababy",
         category=ProductCategory.baby_care,
         description="Hospital-grade suction to clear stuffy baby noses. Hygienic and easy to clean.",
         price=899, mrp=1199, discount_pct=25, stock=40, unit="1 unit",
         image_url="https://placehold.co/300x300/e3f2fd/0d47a1?text=Nasal+Aspirator",
         tags=["baby","nasal","congestion"]),

    # ── Ayurvedic ─────────────────────────────────────────────
    dict(name="Ashwagandha KSM-66 Extract 500mg", brand="Himalaya",
         category=ProductCategory.ayurvedic,
         description="Clinically studied KSM-66 ashwagandha root extract for stress, energy and vitality.",
         dosage="1 capsule twice daily with warm milk", price=399, mrp=499, discount_pct=20,
         stock=110, unit="60 capsules",
         image_url="https://placehold.co/300x300/f1f8e9/1b5e20?text=Ashwagandha",
         tags=["ashwagandha","stress","energy","adaptogen"]),

    dict(name="Triphala Tablets 500mg", brand="Patanjali",
         category=ProductCategory.ayurvedic,
         description="Traditional Ayurvedic digestive tonic. Three fruits for gut health and gentle detox.",
         dosage="2 tablets at bedtime with warm water", price=79, mrp=99, discount_pct=20,
         stock=200, unit="60 tablets",
         image_url="https://placehold.co/300x300/f9fbe7/33691e?text=Triphala",
         tags=["digestion","ayurvedic","detox","triphala"]),

    dict(name="Chyawanprash Special 1kg Jar", brand="Dabur",
         category=ProductCategory.ayurvedic,
         description="45 Ayurvedic herbs including amla. Builds immunity, strength and respiratory health.",
         dosage="1-2 tsp daily with warm milk", price=299, mrp=380, discount_pct=21,
         stock=90, unit="1 kg jar",
         image_url="https://placehold.co/300x300/fff3e0/bf360c?text=Chyawanprash",
         tags=["immunity","chyawanprash","ayurvedic","amla"]),

    dict(name="Shilajit Pure Resin 20g", brand="Upakarma Ayurveda",
         category=ProductCategory.ayurvedic,
         description="85+ minerals in ionic form. Authentic Himalayan shilajit for energy and strength.",
         dosage="150-300mg (pea-sized) daily with warm milk or water", price=699, mrp=899, discount_pct=22,
         stock=50, unit="20g resin jar",
         image_url="https://placehold.co/300x300/eceff1/37474f?text=Shilajit",
         tags=["shilajit","energy","minerals","ayurvedic"]),

    # ── Prescription ──────────────────────────────────────────
    dict(name="Metformin 500mg Tablets (Rx)", brand="Glycomet",
         category=ProductCategory.prescription_drugs,
         description="First-line biguanide medication for type 2 diabetes management.",
         dosage="As prescribed by physician. Usually 500mg twice daily with meals.",
         price=45, mrp=60, discount_pct=25, stock=500, unit="15 tablets",
         requires_rx=True,
         image_url="https://placehold.co/300x300/e8eaf6/283593?text=Metformin",
         tags=["diabetes","prescription","metformin"]),

    dict(name="Atorvastatin 10mg Tablets (Rx)", brand="Lipitor",
         category=ProductCategory.prescription_drugs,
         description="Statin medication for high cholesterol and cardiovascular risk reduction.",
         dosage="As prescribed by physician. Usually 10-80mg once daily.",
         price=99, mrp=135, discount_pct=27, stock=300, unit="10 tablets",
         requires_rx=True,
         image_url="https://placehold.co/300x300/e3f2fd/0d47a1?text=Atorvastatin",
         tags=["cholesterol","prescription","statin","cardiovascular"]),

    dict(name="Amlodipine 5mg Tablets (Rx)", brand="Norvasc",
         category=ProductCategory.prescription_drugs,
         description="Calcium channel blocker for hypertension and angina management.",
         dosage="As prescribed by physician. Usually 5mg once daily.",
         price=55, mrp=75, discount_pct=26, stock=400, unit="10 tablets",
         requires_rx=True,
         image_url="https://placehold.co/300x300/fce4ec/880e4f?text=Amlodipine",
         tags=["blood-pressure","prescription","calcium-blocker"]),
]


def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    created = 0

    # Users
    for u in USERS:
        if not db.query(User).filter(User.email == u["email"]).first():
            db.add(User(**u))
            created += 1
    db.commit()

    # Products
    for pd in PRODUCTS:
        slug = slugify(pd["name"])
        if not db.query(Product).filter(Product.slug == slug).first():
            db.add(Product(slug=slug, **pd))
            created += 1
    db.commit()
    db.close()

    print(f"✅  Seed complete — {len(USERS)} users, {len(PRODUCTS)} products")
    print(f"    Demo credentials:")
    print(f"    Admin:    admin@healthcart.com  / Admin@123")
    print(f"    Customer: ravi@example.com      / User@1234")


if __name__ == "__main__":
    seed()
