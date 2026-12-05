"""
Comprehensive Maharashtra crop database with agronomic requirements, soil compatibility,
water usage, cultivation cost, yield per acre, and market trends relevant to Indian
farmer decision-making.
"""

def get_maharashtra_crop_ids():
    return [crop["id"] for crop in CROP_DATABASE]


def get_maharashtra_crop_options():
    return [
        {"id": crop["id"], "label": crop["name_en"]}
        for crop in CROP_DATABASE
    ]


CROP_DATABASE = [
    {
        "id": "wheat",
        "name_en": "Wheat (गेहूं)",
        "name_hi": "गेहूं",
        "season": "Rabi",
        "suitable_soils": [
            "Alluvial Soil (Gaalachi Mati)",
            "Clay Loam (Chikan Domat Mati)",
            "Red & Yellow Soil (Tambadi Mati)"
        ],
        "min_water_mm": 450,
        "max_water_mm": 650,
        "duration_days": 120,
        "cost_per_acre": 14000,
        "avg_yield_quintals_per_acre": 18,
        "msp_or_base_price": 2275,
        "market_demand_trend": "High & Stable",
        "risk_level": "Low",
        "fertilizer_schedule": [
            {"day": 0, "task": "Basal NPK application (120:60:40 kg/ha)"},
            {"day": 21, "task": "1st Irrigation (CRI stage) + Urea top dressing"},
            {"day": 45, "task": "2nd Irrigation (Tillering stage) + Weed control"},
            {"day": 75, "task": "3rd Irrigation (Flowering stage)"},
            {"day": 105, "task": "Stop irrigation before harvest"}
        ],
        "common_diseases": [
            {"name": "Yellow Rust (पीला रतुआ)", "symptom": "Yellow stripes on leaves", "remedy": "Propiconazole 25% EC spray"},
            {"name": "Loose Smut", "symptom": "Black ear heads", "remedy": "Seed treatment with Vitavax"}
        ]
    },
    {
        "id": "paddy",
        "name_en": "Paddy / Rice (धान)",
        "name_hi": "धान / चावल",
        "season": "Kharif",
        "suitable_soils": [
            "Alluvial Soil (Gaalachi Mati)",
            "Clay Loam (Chikan Domat Mati)",
            "Black Soil / Regur (Kali Mati)"
        ],
        "min_water_mm": 1100,
        "max_water_mm": 1500,
        "duration_days": 135,
        "cost_per_acre": 18500,
        "avg_yield_quintals_per_acre": 22,
        "msp_or_base_price": 2300,
        "market_demand_trend": "Very High",
        "risk_level": "Medium",
        "fertilizer_schedule": [
            {"day": 0, "task": "Puddling and basal NPK application"},
            {"day": 20, "task": "1st Urea application after weeding"},
            {"day": 45, "task": "2nd Urea top dressing at tillering"},
            {"day": 70, "task": "Panicle initiation irrigation & potash spray"}
        ],
        "common_diseases": [
            {"name": "Blast (ब्लास्ट रोग)", "symptom": "Spindle-shaped spots on leaves with gray centers", "remedy": "Tricyclazole 75% WP spray"},
            {"name": "Bacterial Leaf Blight", "symptom": "Yellowish-white water-soaked stripes", "remedy": "Copper oxychloride + Streptocycline"}
        ]
    },
    {
        "id": "soybean",
        "name_en": "Soybean (सोयाबीन)",
        "name_hi": "सोयाबीन",
        "season": "Kharif",
        "suitable_soils": [
            "Black Soil / Regur (Kali Mati)",
            "Clay Loam (Chikan Domat Mati)",
            "Red & Yellow Soil (Tambadi Mati)"
        ],
        "min_water_mm": 500,
        "max_water_mm": 700,
        "duration_days": 100,
        "cost_per_acre": 11000,
        "avg_yield_quintals_per_acre": 10,
        "msp_or_base_price": 4600,
        "market_demand_trend": "High Export Demand",
        "risk_level": "Medium",
        "fertilizer_schedule": [
            {"day": 0, "task": "Rhizobium inoculation & basal SSP + MOP"},
            {"day": 30, "task": "Interculturing and manual weeding"},
            {"day": 45, "task": "Yellow mosaic virus vector check"}
        ],
        "common_diseases": [
            {"name": "Collar Rot", "symptom": "White fungal growth near soil line", "remedy": "Trichoderma seed treatment"},
            {"name": "Stem Fly", "symptom": "Wilting and dried plants", "remedy": "Thiamethoxam seed dressing"}
        ]
    },
    {
        "id": "cotton",
        "name_en": "Cotton (कपास)",
        "name_hi": "कपास",
        "season": "Kharif",
        "suitable_soils": [
            "Black Soil / Regur (Kali Mati)",
            "Alluvial Soil (Gaalachi Mati)",
            "Clay Loam (Chikan Domat Mati)"
        ],
        "min_water_mm": 700,
        "max_water_mm": 1200,
        "duration_days": 160,
        "cost_per_acre": 22000,
        "avg_yield_quintals_per_acre": 9,
        "msp_or_base_price": 6620,
        "market_demand_trend": "High Industrial Demand",
        "risk_level": "High",
        "fertilizer_schedule": [
            {"day": 0, "task": "Deep plowing and baseline organic manure"},
            {"day": 30, "task": "Nitrogen split dose + Earthing up"},
            {"day": 60, "task": "Boll formation micro-nutrient spray (MgSO4)"}
        ],
        "common_diseases": [
            {"name": "Pink Bollworm (गुलाबी सुंडी)", "symptom": "Damaged bolls and stained lint", "remedy": "Pheromone traps and Quinalphos"},
            {"name": "Leaf Curl Virus", "symptom": "Upward curling of leaves", "remedy": "Imidacloprid for whitefly control"}
        ]
    },
    {
        "id": "mustard",
        "name_en": "Mustard (सरसों)",
        "name_hi": "सरसों",
        "season": "Rabi",
        "suitable_soils": [
            "Sandy / Arid Soil (Valuchi Mati)",
            "Alluvial Soil (Gaalachi Mati)",
            "Clay Loam (Chikan Domat Mati)"
        ],
        "min_water_mm": 350,
        "max_water_mm": 500,
        "duration_days": 110,
        "cost_per_acre": 9500,
        "avg_yield_quintals_per_acre": 8,
        "msp_or_base_price": 5650,
        "market_demand_trend": "High Edible Oil Demand",
        "risk_level": "Low",
        "fertilizer_schedule": [
            {"day": 0, "task": "Basal application of N, P, K and Sulphur"},
            {"day": 30, "task": "1st Irrigation at Rosette stage + Thinning"}
        ],
        "common_diseases": [
            {"name": "Alternaria Blight", "symptom": "Concentric dark brown spots on leaves", "remedy": "Mancozeb 75% WP spray"},
            {"name": "White Rust", "symptom": "White pustules on underside of leaves", "remedy": "Metalaxyl spray"}
        ]
    },
    {
        "id": "chana",
        "name_en": "Chickpea / Chana (चना)",
        "name_hi": "चना",
        "season": "Rabi",
        "suitable_soils": [
            "Red & Yellow Soil (Tambadi Mati)",
            "Black Soil / Regur (Kali Mati)",
            "Clay Loam (Chikan Domat Mati)"
        ],
        "min_water_mm": 250,
        "max_water_mm": 400,
        "duration_days": 120,
        "cost_per_acre": 10000,
        "avg_yield_quintals_per_acre": 7.5,
        "msp_or_base_price": 5440,
        "market_demand_trend": "Very High Protein Demand",
        "risk_level": "Low",
        "fertilizer_schedule": [
            {"day": 0, "task": "Phosphorus rich basal application (SSP)"},
            {"day": 45, "task": "Nipping (topping) to encourage branching"}
        ],
        "common_diseases": [
            {"name": "Fusarium Wilt", "symptom": "Sudden yellowing and drooping of seedlings", "remedy": "Seed treatment with Carbendazim + Thiram"},
            {"name": "Pod Borer", "symptom": "Circular holes in pods", "remedy": "HaNPV or Emamectin benzoate"}
        ]
    },
    {
        "id": "maize",
        "name_en": "Maize / Corn (मक्का)",
        "name_hi": "मक्का",
        "season": "Kharif / Rabi",
        "suitable_soils": [
            "Alluvial Soil (Gaalachi Mati)",
            "Red & Yellow Soil (Tambadi Mati)",
            "Clay Loam (Chikan Domat Mati)"
        ],
        "min_water_mm": 500,
        "max_water_mm": 800,
        "duration_days": 95,
        "cost_per_acre": 12500,
        "avg_yield_quintals_per_acre": 24,
        "msp_or_base_price": 2225,
        "market_demand_trend": "High Poultry & Ethanol Demand",
        "risk_level": "Low",
        "fertilizer_schedule": [
            {"day": 0, "task": "Basal NPK application"},
            {"day": 25, "task": "Knee-high stage nitrogen side dressing"},
            {"day": 50, "task": "Tasselling stage irrigation"}
        ],
        "common_diseases": [
            {"name": "Fall Armyworm (फॉल आर्मीवर्म)", "symptom": "Shothole damage in whorl leaves", "remedy": "Spinetoram 12.5% SC spray"},
            {"name": "Maydis Leaf Blight", "symptom": "Elliptical tan lesions on leaves", "remedy": "Propiconazole spray"}
        ]
    },
    {
        "id": "tomato",
        "name_en": "Tomato (टमाटर)",
        "name_hi": "टमाटर",
        "season": "Zaid / All Season",
        "suitable_soils": [
            "Alluvial Soil (Gaalachi Mati)",
            "Clay Loam (Chikan Domat Mati)",
            "Sandy / Arid Soil (Valuchi Mati)"
        ],
        "min_water_mm": 600,
        "max_water_mm": 900,
        "duration_days": 90,
        "cost_per_acre": 28000,
        "avg_yield_quintals_per_acre": 120,
        "msp_or_base_price": 2000,
        "market_demand_trend": "High Fluctuating (High Peak Profit)",
        "risk_level": "High",
        "fertilizer_schedule": [
            {"day": 0, "task": "FYM + Bed preparation & staking setup"},
            {"day": 15, "task": "Drip fertigation with soluble NPK 19:19:19"},
            {"day": 45, "task": "Calcium Nitrate spray to prevent blossom end rot"}
        ],
        "common_diseases": [
            {"name": "Early Blight", "symptom": "Target-board concentric rings on leaves", "remedy": "Chlorothalonil or Mancozeb"},
            {"name": "Tomato Leaf Curl Virus", "symptom": "Stunted growth and curled yellow leaves", "remedy": "Control whiteflies with Imidacloprid"}
        ]
    },
    {
        "id": "sugarcane",
        "name_en": "Sugarcane (आंबा / गूळ)",
        "name_hi": "गन्ना",
        "season": "Kharif",
        "suitable_soils": [
            "Alluvial Soil (Gaalachi Mati)",
            "Black Soil / Regur (Kali Mati)",
            "Clay Loam (Chikan Domat Mati)"
        ],
        "min_water_mm": 1700,
        "max_water_mm": 2400,
        "duration_days": 300,
        "cost_per_acre": 42000,
        "avg_yield_quintals_per_acre": 420,
        "msp_or_base_price": 320,
        "market_demand_trend": "Very High Industrial Demand",
        "risk_level": "Medium",
        "fertilizer_schedule": [
            {"day": 0, "task": "Deep ploughing + FYM + 3-budded setts"},
            {"day": 80, "task": "Nitrogen top dressing and weeding"},
            {"day": 150, "task": "Earthing up and drainage management"}
        ],
        "common_diseases": [
            {"name": "Red Rot", "symptom": "Reddish lesion inside cane", "remedy": "Plant disease-free setts and Trichoderma treatment"},
            {"name": "Borers", "symptom": "Tunnel damage and dead heart", "remedy": "Need-based insecticide spray and sanitation"}
        ]
    },
    {
        "id": "onion",
        "name_en": "Onion (कांदा)",
        "name_hi": "प्याज",
        "season": "Kharif / Rabi",
        "suitable_soils": [
            "Alluvial Soil (Gaalachi Mati)",
            "Sandy / Arid Soil (Valuchi Mati)",
            "Clay Loam (Chikan Domat Mati)"
        ],
        "min_water_mm": 500,
        "max_water_mm": 800,
        "duration_days": 120,
        "cost_per_acre": 26000,
        "avg_yield_quintals_per_acre": 90,
        "msp_or_base_price": 1800,
        "market_demand_trend": "High Price Volatility",
        "risk_level": "Medium",
        "fertilizer_schedule": [
            {"day": 0, "task": "Raised bed preparation and basal compost"},
            {"day": 25, "task": "Nitrogen side dressing and weeding"},
            {"day": 60, "task": "Bulb formation irrigation"}
        ],
        "common_diseases": [
            {"name": "Downy Mildew", "symptom": "Purplish patches on leaves", "remedy": "Metalaxyl + Mancozeb spray"},
            {"name": "Thrips", "symptom": "Silver streaks and distorted leaves", "remedy": "Spinosad or Fipronil spray"}
        ]
    },
    {
        "id": "tur",
        "name_en": "Tur / Pigeon Pea (तूर)",
        "name_hi": "तूर / अरहर",
        "season": "Kharif",
        "suitable_soils": [
            "Black Soil / Regur (Kali Mati)",
            "Red & Yellow Soil (Tambadi Mati)",
            "Clay Loam (Chikan Domat Mati)"
        ],
        "min_water_mm": 350,
        "max_water_mm": 600,
        "duration_days": 150,
        "cost_per_acre": 12000,
        "avg_yield_quintals_per_acre": 8,
        "msp_or_base_price": 6200,
        "market_demand_trend": "Very High Pulse Demand",
        "risk_level": "Medium",
        "fertilizer_schedule": [
            {"day": 0, "task": "Seed treatment with Rhizobium and basal DAP"},
            {"day": 30, "task": "Inter-row weeding and nipping"},
            {"day": 90, "task": "Pod development irrigation if dry spell"}
        ],
        "common_diseases": [
            {"name": "Wilt", "symptom": "Yellowing with drooping plants", "remedy": "Seed treatment and soil drenching with Trichoderma"},
            {"name": "Pod Borer", "symptom": "Entry holes in pods", "remedy": "Use pheromone traps and insecticide"}
        ]
    },
    {
        "id": "groundnut",
        "name_en": "Groundnut (भुईमूग)",
        "name_hi": "मूंगफली",
        "season": "Kharif",
        "suitable_soils": [
            "Sandy / Arid Soil (Valuchi Mati)",
            "Red & Yellow Soil (Tambadi Mati)",
            "Black Soil / Regur (Kali Mati)"
        ],
        "min_water_mm": 450,
        "max_water_mm": 700,
        "duration_days": 120,
        "cost_per_acre": 18000,
        "avg_yield_quintals_per_acre": 14,
        "msp_or_base_price": 6100,
        "market_demand_trend": "High Oilseed Demand",
        "risk_level": "Medium",
        "fertilizer_schedule": [
            {"day": 0, "task": "Gypsum application and basal phosphorus"},
            {"day": 35, "task": "Weeding and peg formation irrigation"},
            {"day": 70, "task": "Drought stress monitoring"}
        ],
        "common_diseases": [
            {"name": "Leaf Spot", "symptom": "Dark brown spots on leaves", "remedy": "Chlorothalonil or Mancozeb spray"},
            {"name": "Rust", "symptom": "Brown pustules on leaves", "remedy": "Suitable fungicidal spray at early onset"}
        ]
    },
    {
        "id": "jowar",
        "name_en": "Jowar / Sorghum (ज्वारी)",
        "name_hi": "ज्वार",
        "season": "Kharif / Rabi",
        "suitable_soils": [
            "Black Soil / Regur (Kali Mati)",
            "Red & Yellow Soil (Tambadi Mati)",
            "Clay Loam (Chikan Domat Mati)"
        ],
        "min_water_mm": 400,
        "max_water_mm": 650,
        "duration_days": 110,
        "cost_per_acre": 9000,
        "avg_yield_quintals_per_acre": 12,
        "msp_or_base_price": 2700,
        "market_demand_trend": "Moderate & Stable",
        "risk_level": "Low",
        "fertilizer_schedule": [
            {"day": 0, "task": "Basal NPK with FYM"},
            {"day": 25, "task": "Thinning and weeding"},
            {"day": 55, "task": "Ear-head emergence check"}
        ],
        "common_diseases": [
            {"name": "Anthracnose", "symptom": "Black lesions on stems", "remedy": "Copper-based fungicide"},
            {"name": "Shoot Fly", "symptom": "Dead hearts at vegetative stage", "remedy": "Seed treatment + timely spray"}
        ]
    },
    {
        "id": "bajra",
        "name_en": "Bajra / Pearl Millet (बाजरी)",
        "name_hi": "बाजरा",
        "season": "Kharif",
        "suitable_soils": [
            "Sandy / Arid Soil (Valuchi Mati)",
            "Red & Yellow Soil (Tambadi Mati)",
            "Alluvial Soil (Gaalachi Mati)"
        ],
        "min_water_mm": 300,
        "max_water_mm": 550,
        "duration_days": 80,
        "cost_per_acre": 7000,
        "avg_yield_quintals_per_acre": 10,
        "msp_or_base_price": 2550,
        "market_demand_trend": "Moderate & Region-Specific",
        "risk_level": "Low",
        "fertilizer_schedule": [
            {"day": 0, "task": "Basal phosphorus and FYM"},
            {"day": 20, "task": "Nitrogen top dressing"},
            {"day": 45, "task": "Interculturing and moisture conservation"}
        ],
        "common_diseases": [
            {"name": "Smut", "symptom": "Black grains in earhead", "remedy": "Seed treatment and resistant varieties"},
            {"name": "Ergot", "symptom": "Honeydew-like secretion on earhead", "remedy": "Field sanitation and crop rotation"}
        ]
    },
    {
        "id": "grape",
        "name_en": "Grape / Draksha (द्राक्ष)",
        "name_hi": "अंगूर",
        "season": "All Season",
        "suitable_soils": [
            "Alluvial Soil (Gaalachi Mati)",
            "Red & Yellow Soil (Tambadi Mati)",
            "Clay Loam (Chikan Domat Mati)"
        ],
        "min_water_mm": 700,
        "max_water_mm": 1100,
        "duration_days": 180,
        "cost_per_acre": 65000,
        "avg_yield_quintals_per_acre": 90,
        "msp_or_base_price": 3200,
        "market_demand_trend": "High Export & Fresh Market Demand",
        "risk_level": "Medium",
        "fertilizer_schedule": [
            {"day": 0, "task": "Soil organic matter build-up and pit preparation"},
            {"day": 40, "task": "Drip fertigation and canopy pruning"},
            {"day": 120, "task": "Berry sizing micronutrient spray"}
        ],
        "common_diseases": [
            {"name": "Powdery Mildew", "symptom": "White powder on leaves and berries", "remedy": "Sulfur spray and canopy ventilation"},
            {"name": "Downy Mildew", "symptom": "Angular yellow spots on leaves", "remedy": "Copper fungicide and drip irrigation management"}
        ]
    },
    {
        "id": "banana",
        "name_en": "Banana (केळ)",
        "name_hi": "केला",
        "season": "All Season",
        "suitable_soils": [
            "Alluvial Soil (Gaalachi Mati)",
            "Clay Loam (Chikan Domat Mati)",
            "Black Soil / Regur (Kali Mati)"
        ],
        "min_water_mm": 1200,
        "max_water_mm": 1800,
        "duration_days": 360,
        "cost_per_acre": 50000,
        "avg_yield_quintals_per_acre": 250,
        "msp_or_base_price": 1500,
        "market_demand_trend": "High Domestic Market",
        "risk_level": "Medium",
        "fertilizer_schedule": [
            {"day": 0, "task": "Pit filling and sucker selection"},
            {"day": 30, "task": "Nitrogen and potassium fertigation"},
            {"day": 120, "task": "Flowering support and bunch management"}
        ],
        "common_diseases": [
            {"name": "Panama Wilt", "symptom": "Yellowing and collapsing leaves", "remedy": "Use resistant sucker and sanitation"},
            {"name": "Sigatoka", "symptom": "Dark streaks on leaves", "remedy": "Timely fungicidal spray"}
        ]
    },
    {
        "id": "pomegranate",
        "name_en": "Pomegranate (डाळिंब)",
        "name_hi": "अनार",
        "season": "All Season",
        "suitable_soils": [
            "Red & Yellow Soil (Tambadi Mati)",
            "Sandy / Arid Soil (Valuchi Mati)",
            "Black Soil / Regur (Kali Mati)"
        ],
        "min_water_mm": 600,
        "max_water_mm": 850,
        "duration_days": 210,
        "cost_per_acre": 55000,
        "avg_yield_quintals_per_acre": 65,
        "msp_or_base_price": 2800,
        "market_demand_trend": "High Fresh Fruit Demand",
        "risk_level": "Medium",
        "fertilizer_schedule": [
            {"day": 0, "task": "Pit preparation and organic compost"},
            {"day": 60, "task": "Nutrient scheduling + training"},
            {"day": 150, "task": "Fruit set and fruit development nutrition"}
        ],
        "common_diseases": [
            {"name": "Bacterial Blight", "symptom": "Leaf and fruit spots with yellow halo", "remedy": "Copper sprays and sanitary pruning"},
            {"name": "Fruit Borer", "symptom": "Entry holes in maturing fruit", "remedy": "Pruning and pheromone traps"}
        ]
    },
    {
        "id": "chilli",
        "name_en": "Chilli / Mirchi (मिरची)",
        "name_hi": "मिर्च",
        "season": "Kharif / Rabi",
        "suitable_soils": [
            "Black Soil / Regur (Kali Mati)",
            "Alluvial Soil (Gaalachi Mati)",
            "Clay Loam (Chikan Domat Mati)"
        ],
        "min_water_mm": 550,
        "max_water_mm": 850,
        "duration_days": 110,
        "cost_per_acre": 22000,
        "avg_yield_quintals_per_acre": 40,
        "msp_or_base_price": 4000,
        "market_demand_trend": "High Spices Market",
        "risk_level": "Medium",
        "fertilizer_schedule": [
            {"day": 0, "task": "Nursery and transplanting with FYM"},
            {"day": 25, "task": "NPK split application"},
            {"day": 70, "task": "Flowering and fruit set irrigation"}
        ],
        "common_diseases": [
            {"name": "Die-back", "symptom": "Drying tips and branch wilting", "remedy": "Bordeaux spray and drip management"},
            {"name": "Thrips", "symptom": "Leaf curl and scarring on fruits", "remedy": "Insecticide rotation and sticky traps"}
        ]
    }
]
