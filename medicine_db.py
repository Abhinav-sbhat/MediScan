"""
Medicine Database
Contains comprehensive information about common medications including:
- Therapeutic purpose and uses
- Dosage instructions
- Side effects and precautions
- Drug interactions
- Contraindications
"""

MEDICINE_DATABASE = {
    "PARACETAMOL": {
        "generic_name": "Paracetamol (Acetaminophen)",
        "brand_names": ["Tylenol", "Panadol", "Crocin", "Dolo"],
        "therapeutic_class": "Analgesic and Antipyretic",
        "purpose": "Used to treat mild to moderate pain and reduce fever. Commonly used for headaches, muscle aches, arthritis, backaches, toothaches, colds, and fevers.",
        "dosage": {
            "adults": "500mg to 1000mg every 4-6 hours as needed. Maximum 4000mg per day.",
            "children": "10-15mg per kg body weight every 4-6 hours. Consult pediatrician for exact dosing."
        },
        "side_effects": [
            "Rare allergic reactions (skin rash, swelling)",
            "Liver damage with overdose",
            "Nausea or stomach upset (rare)"
        ],
        "precautions": [
            "Do not exceed maximum daily dose",
            "Avoid alcohol while taking this medication",
            "Consult doctor if you have liver disease",
            "Check other medications for paracetamol content to avoid overdose"
        ],
        "interactions": [
            "Warfarin (blood thinner) - may increase bleeding risk",
            "Alcohol - increases risk of liver damage",
            "Other paracetamol-containing medications"
        ],
        "contraindications": [
            "Severe liver disease",
            "Known allergy to paracetamol"
        ]
    },
    
    "IBUPROFEN": {
        "generic_name": "Ibuprofen",
        "brand_names": ["Advil", "Motrin", "Brufen", "Nurofen"],
        "therapeutic_class": "Nonsteroidal Anti-inflammatory Drug (NSAID)",
        "purpose": "Used to reduce inflammation, pain, and fever. Effective for arthritis, muscle pain, dental pain, menstrual cramps, and minor injuries.",
        "dosage": {
            "adults": "200-400mg every 4-6 hours as needed. Maximum 1200mg per day without prescription.",
            "children": "5-10mg per kg body weight every 6-8 hours. Consult pediatrician."
        },
        "side_effects": [
            "Stomach upset, heartburn, nausea",
            "Dizziness, headache",
            "Increased risk of heart attack or stroke with long-term use",
            "Kidney problems with prolonged use"
        ],
        "precautions": [
            "Take with food to reduce stomach upset",
            "Do not use if you have stomach ulcers",
            "Monitor blood pressure during long-term use",
            "Stay hydrated"
        ],
        "interactions": [
            "Blood thinners (warfarin) - increases bleeding risk",
            "ACE inhibitors - may reduce effectiveness",
            "Aspirin - increases stomach bleeding risk",
            "Lithium - may increase lithium levels"
        ],
        "contraindications": [
            "Active stomach ulcers or bleeding",
            "Severe heart failure",
            "Severe kidney disease",
            "Allergy to NSAIDs or aspirin"
        ]
    },
    
    "ASPIRIN": {
        "generic_name": "Acetylsalicylic Acid",
        "brand_names": ["Bayer", "Ecosprin", "Disprin"],
        "therapeutic_class": "NSAID, Antiplatelet Agent",
        "purpose": "Used for pain relief, fever reduction, inflammation, and prevention of heart attacks and strokes. Low-dose aspirin is used for cardiovascular protection.",
        "dosage": {
            "adults": "325-650mg every 4 hours for pain/fever. 75-100mg daily for heart protection.",
            "children": "Not recommended for children under 16 due to Reye's syndrome risk."
        },
        "side_effects": [
            "Stomach irritation, heartburn",
            "Increased bleeding risk",
            "Ringing in ears (tinnitus) with high doses",
            "Allergic reactions in sensitive individuals"
        ],
        "precautions": [
            "Take with food to reduce stomach upset",
            "Monitor for signs of bleeding",
            "Inform doctors/dentists about aspirin use before procedures",
            "Do not give to children with viral infections"
        ],
        "interactions": [
            "Warfarin - significantly increases bleeding risk",
            "Other NSAIDs - increases stomach bleeding risk",
            "Methotrexate - may increase toxicity",
            "Alcohol - increases stomach bleeding risk"
        ],
        "contraindications": [
            "Active bleeding disorders",
            "Stomach ulcers",
            "Severe liver or kidney disease",
            "Children under 16 with viral infections",
            "Allergy to salicylates"
        ]
    },
    
    "AMOXICILLIN": {
        "generic_name": "Amoxicillin",
        "brand_names": ["Amoxil", "Trimox", "Moxatag"],
        "therapeutic_class": "Penicillin Antibiotic",
        "purpose": "Used to treat bacterial infections including respiratory tract infections, urinary tract infections, skin infections, and dental infections.",
        "dosage": {
            "adults": "250-500mg every 8 hours or 500-875mg every 12 hours, depending on infection severity.",
            "children": "20-40mg per kg per day divided into 2-3 doses."
        },
        "side_effects": [
            "Diarrhea, nausea, vomiting",
            "Allergic reactions (rash, hives, breathing difficulty)",
            "Yeast infections (thrush)",
            "Stomach upset"
        ],
        "precautions": [
            "Complete the full course even if feeling better",
            "Take with food if stomach upset occurs",
            "Inform doctor of any allergies",
            "May reduce effectiveness of birth control pills"
        ],
        "interactions": [
            "Oral contraceptives - may reduce effectiveness",
            "Warfarin - may increase bleeding risk",
            "Allopurinol - increases risk of skin rash",
            "Probenecid - increases amoxicillin levels"
        ],
        "contraindications": [
            "Allergy to penicillin or beta-lactam antibiotics",
            "History of severe allergic reactions to antibiotics",
            "Infectious mononucleosis"
        ]
    },
    
    "OMEPRAZOLE": {
        "generic_name": "Omeprazole",
        "brand_names": ["Prilosec", "Losec", "Zegerid"],
        "therapeutic_class": "Proton Pump Inhibitor (PPI)",
        "purpose": "Used to treat gastroesophageal reflux disease (GERD), stomach ulcers, and conditions with excess stomach acid production.",
        "dosage": {
            "adults": "20-40mg once daily before breakfast. Treatment duration varies by condition.",
            "children": "Dosing based on weight, typically 0.7-3.3mg per kg once daily."
        },
        "side_effects": [
            "Headache, nausea, diarrhea",
            "Stomach pain, constipation",
            "Increased risk of bone fractures with long-term use",
            "Vitamin B12 deficiency with prolonged use"
        ],
        "precautions": [
            "Take before meals for best effect",
            "May mask symptoms of stomach cancer",
            "Monitor magnesium levels with long-term use",
            "Gradual discontinuation may be needed"
        ],
        "interactions": [
            "Clopidogrel - may reduce effectiveness",
            "Warfarin - may increase bleeding risk",
            "Digoxin - may increase digoxin levels",
            "Iron supplements - may reduce iron absorption"
        ],
        "contraindications": [
            "Allergy to omeprazole or other PPIs",
            "Use with rilpivirine (HIV medication)"
        ]
    },
    
    "METFORMIN": {
        "generic_name": "Metformin Hydrochloride",
        "brand_names": ["Glucophage", "Fortamet", "Riomet"],
        "therapeutic_class": "Antidiabetic (Biguanide)",
        "purpose": "Used to treat type 2 diabetes by improving insulin sensitivity and reducing glucose production by the liver. Also used in polycystic ovary syndrome (PCOS).",
        "dosage": {
            "adults": "500mg twice daily with meals, may increase to 1000mg twice daily. Maximum 2550mg per day.",
            "extended_release": "500-2000mg once daily with evening meal."
        },
        "side_effects": [
            "Nausea, vomiting, diarrhea",
            "Metallic taste in mouth",
            "Abdominal discomfort",
            "Rare but serious: lactic acidosis"
        ],
        "precautions": [
            "Take with meals to reduce stomach upset",
            "Monitor kidney function regularly",
            "Stop before contrast dye procedures",
            "Monitor vitamin B12 levels with long-term use"
        ],
        "interactions": [
            "Contrast dye - increased risk of kidney problems",
            "Alcohol - increases risk of lactic acidosis",
            "Diuretics - may affect kidney function",
            "Corticosteroids - may increase blood sugar"
        ],
        "contraindications": [
            "Severe kidney disease",
            "Acute heart failure",
            "Severe liver disease",
            "Diabetic ketoacidosis",
            "Alcoholism"
        ]
    },
    
    "ATORVASTATIN": {
        "generic_name": "Atorvastatin Calcium",
        "brand_names": ["Lipitor", "Torvast", "Atorlip"],
        "therapeutic_class": "HMG-CoA Reductase Inhibitor (Statin)",
        "purpose": "Used to lower cholesterol and triglyceride levels in the blood, reducing the risk of heart disease, heart attacks, and strokes.",
        "dosage": {
            "adults": "10-80mg once daily. Starting dose usually 10-20mg, may be adjusted based on response.",
            "children": "10mg once daily for familial hypercholesterolemia (age 10-17)."
        },
        "side_effects": [
            "Muscle pain or weakness",
            "Liver enzyme elevation",
            "Headache, nausea",
            "Rare but serious: rhabdomyolysis (muscle breakdown)"
        ],
        "precautions": [
            "Monitor liver function tests",
            "Report unexplained muscle pain immediately",
            "Avoid grapefruit juice",
            "Use effective contraception if of childbearing age"
        ],
        "interactions": [
            "Grapefruit juice - increases drug levels",
            "Warfarin - may increase bleeding risk",
            "Cyclosporine - increases atorvastatin levels",
            "Certain antibiotics - may increase muscle toxicity risk"
        ],
        "contraindications": [
            "Active liver disease",
            "Pregnancy and breastfeeding",
            "Known allergy to statins",
            "Unexplained elevated liver enzymes"
        ]
    },
    
    "LISINOPRIL": {
        "generic_name": "Lisinopril",
        "brand_names": ["Prinivil", "Zestril"],
        "therapeutic_class": "ACE Inhibitor",
        "purpose": "Used to treat high blood pressure (hypertension) and heart failure. Also used to improve survival after heart attacks.",
        "dosage": {
            "adults": "5-40mg once daily for hypertension. 2.5-20mg once daily for heart failure.",
            "elderly": "Start with lower doses and adjust gradually."
        },
        "side_effects": [
            "Dry cough (most common)",
            "Dizziness, lightheadedness",
            "Elevated potassium levels",
            "Rare but serious: angioedema (swelling of face/throat)"
        ],
        "precautions": [
            "Monitor blood pressure and kidney function",
            "Rise slowly from sitting/lying position",
            "Monitor potassium levels",
            "Stay hydrated"
        ],
        "interactions": [
            "Potassium supplements - may cause high potassium",
            "NSAIDs - may reduce effectiveness and affect kidneys",
            "Lithium - may increase lithium levels",
            "Diuretics - may cause excessive blood pressure lowering"
        ],
        "contraindications": [
            "History of angioedema",
            "Pregnancy",
            "Bilateral renal artery stenosis",
            "Known allergy to ACE inhibitors"
        ]
    },
    
    "AMLODIPINE": {
        "generic_name": "Amlodipine Besylate",
        "brand_names": ["Norvasc", "Amlong", "Amlip"],
        "therapeutic_class": "Calcium Channel Blocker",
        "purpose": "Used to treat high blood pressure (hypertension) and certain types of chest pain (angina). Helps relax blood vessels and improve blood flow.",
        "dosage": {
            "adults": "2.5-10mg once daily. Starting dose usually 2.5-5mg daily.",
            "elderly": "Start with 2.5mg once daily."
        },
        "side_effects": [
            "Swelling of ankles/feet (edema)",
            "Dizziness, flushing",
            "Fatigue, palpitations",
            "Gum swelling (rare)"
        ],
        "precautions": [
            "Monitor blood pressure regularly",
            "Rise slowly from sitting/lying position",
            "Maintain good dental hygiene",
            "Regular medical check-ups"
        ],
        "interactions": [
            "Grapefruit juice - may increase drug levels",
            "Beta-blockers - may enhance blood pressure lowering",
            "Simvastatin - may increase simvastatin levels",
            "CYP3A4 inhibitors - may increase amlodipine levels"
        ],
        "contraindications": [
            "Severe aortic stenosis",
            "Cardiogenic shock",
            "Known allergy to dihydropyridine calcium channel blockers"
        ]
    },
    
    "LEVOTHYROXINE": {
        "generic_name": "Levothyroxine Sodium",
        "brand_names": ["Synthroid", "Levoxyl", "Eltroxin"],
        "therapeutic_class": "Thyroid Hormone Replacement",
        "purpose": "Used to treat hypothyroidism (underactive thyroid) and to prevent goiter. Replaces or supplements the thyroid hormone thyroxine.",
        "dosage": {
            "adults": "25-200mcg once daily on empty stomach. Dose individualized based on blood tests.",
            "children": "Dosing based on weight and age, typically 10-15mcg per kg daily."
        },
        "side_effects": [
            "Symptoms of hyperthyroidism if overdosed (rapid heartbeat, sweating, nervousness)",
            "Hair loss (temporary, especially in children)",
            "Headache, insomnia",
            "Weight changes"
        ],
        "precautions": [
            "Take on empty stomach, 30-60 minutes before breakfast",
            "Regular monitoring of thyroid function tests",
            "Avoid taking with calcium, iron, or coffee",
            "Consistent timing of daily dose"
        ],
        "interactions": [
            "Calcium and iron supplements - reduce absorption",
            "Warfarin - may increase bleeding risk",
            "Diabetes medications - may need dose adjustments",
            "Coffee, fiber - may reduce absorption"
        ],
        "contraindications": [
            "Untreated adrenal insufficiency",
            "Acute myocardial infarction",
            "Thyrotoxicosis",
            "Known allergy to levothyroxine"
        ]
    },
    
    "CEPHALEXIN": {
        "generic_name": "Cephalexin",
        "brand_names": ["Keflex", "Keftab", "Biocef"],
        "therapeutic_class": "Cephalosporin Antibiotic",
        "purpose": "Used to treat bacterial infections including respiratory tract infections, skin infections, urinary tract infections, and bone infections.",
        "dosage": {
            "adults": "250-500mg every 6 hours or 500mg-1g every 12 hours.",
            "children": "25-50mg per kg per day divided into 2-4 doses."
        },
        "side_effects": [
            "Diarrhea, nausea, vomiting",
            "Stomach upset, abdominal pain",
            "Allergic reactions (rash, hives)",
            "Yeast infections"
        ],
        "precautions": [
            "Complete full course of treatment",
            "Take with food if stomach upset occurs",
            "Monitor for signs of allergic reactions",
            "May reduce effectiveness of birth control pills"
        ],
        "interactions": [
            "Oral contraceptives - may reduce effectiveness",
            "Warfarin - may increase bleeding risk",
            "Probenecid - increases cephalexin levels",
            "Live vaccines - may reduce vaccine effectiveness"
        ],
        "contraindications": [
            "Allergy to cephalosporin antibiotics",
            "History of severe allergic reactions to penicillin",
            "Kidney disease (dose adjustment needed)"
        ]
    },
    
    "FUROSEMIDE": {
        "generic_name": "Furosemide",
        "brand_names": ["Lasix", "Diuril"],
        "therapeutic_class": "Loop Diuretic",
        "purpose": "Used to treat fluid retention (edema) and high blood pressure. Helps the body eliminate excess water and salt through urination.",
        "dosage": {
            "adults": "20-80mg once or twice daily. May be increased based on response.",
            "elderly": "Start with lower doses and adjust gradually."
        },
        "side_effects": [
            "Dehydration, dizziness",
            "Low blood pressure",
            "Electrolyte imbalances (low potassium, sodium)",
            "Kidney problems with long-term use"
        ],
        "precautions": [
            "Monitor fluid intake and output",
            "Regular monitoring of electrolytes and kidney function",
            "Rise slowly from sitting/lying position",
            "Maintain adequate fluid intake"
        ],
        "interactions": [
            "Lithium - may increase lithium toxicity",
            "NSAIDs - may reduce effectiveness",
            "Digoxin - increased risk of toxicity with low potassium",
            "ACE inhibitors - may cause excessive blood pressure lowering"
        ],
        "contraindications": [
            "Anuria (inability to urinate)",
            "Severe kidney or liver disease",
            "Severe electrolyte imbalances",
            "Known allergy to sulfonamides"
        ]
    },
    
    "PREDNISONE": {
        "generic_name": "Prednisone",
        "brand_names": ["Deltasone", "Prednicot", "Sterapred"],
        "therapeutic_class": "Corticosteroid",
        "purpose": "Used to treat inflammation, autoimmune conditions, allergic reactions, and certain cancers. Suppresses the immune system and reduces inflammation.",
        "dosage": {
            "adults": "5-80mg daily depending on condition. Usually tapered gradually when discontinuing.",
            "children": "Dosing based on weight and condition, typically 0.5-2mg per kg daily."
        },
        "side_effects": [
            "Increased appetite, weight gain",
            "Mood changes, insomnia",
            "Increased infection risk",
            "High blood sugar, bone thinning with long-term use"
        ],
        "precautions": [
            "Take with food to reduce stomach upset",
            "Do not stop suddenly - must be tapered gradually",
            "Monitor blood sugar and blood pressure",
            "Avoid live vaccines while taking"
        ],
        "interactions": [
            "NSAIDs - increased risk of stomach bleeding",
            "Diabetes medications - may need dose adjustments",
            "Blood thinners - may increase bleeding risk",
            "Vaccines - may reduce effectiveness"
        ],
        "contraindications": [
            "Systemic fungal infections",
            "Live virus vaccines",
            "Peptic ulcer disease (relative contraindication)"
        ]
    },
    
    "HYDROCHLOROTHIAZIDE": {
        "generic_name": "Hydrochlorothiazide",
        "brand_names": ["Microzide", "HCTZ"],
        "therapeutic_class": "Thiazide Diuretic",
        "purpose": "Used to treat high blood pressure and fluid retention. Works by helping kidneys remove excess water and salt from the body.",
        "dosage": {
            "adults": "12.5-50mg once daily for hypertension. 25-100mg daily for edema.",
            "elderly": "Start with lower doses."
        },
        "side_effects": [
            "Dizziness, headache",
            "Low potassium levels",
            "Increased urination",
            "Sensitivity to sunlight"
        ],
        "precautions": [
            "Monitor electrolytes regularly",
            "Use sunscreen and protective clothing",
            "Monitor blood sugar in diabetics",
            "Maintain adequate potassium intake"
        ],
        "interactions": [
            "Lithium - may increase lithium levels",
            "NSAIDs - may reduce effectiveness",
            "Diabetes medications - may increase blood sugar",
            "Cholestyramine - may reduce absorption"
        ],
        "contraindications": [
            "Anuria",
            "Severe kidney or liver disease",
            "Allergy to sulfonamides",
            "Severe electrolyte imbalances"
        ]
    },
    
    "ALPRAZOLAM": {
        "generic_name": "Alprazolam",
        "brand_names": ["Xanax", "Niravam"],
        "therapeutic_class": "Benzodiazepine",
        "purpose": "Used to treat anxiety disorders and panic disorder. Works by enhancing the effects of GABA in the brain to produce calming effects.",
        "dosage": {
            "adults": "0.25-0.5mg three times daily for anxiety. May be increased gradually.",
            "elderly": "Start with 0.25mg twice daily."
        },
        "side_effects": [
            "Drowsiness, dizziness",
            "Memory problems",
            "Coordination difficulties",
            "Dependency with long-term use"
        ],
        "precautions": [
            "Avoid alcohol while taking",
            "Do not drive or operate machinery",
            "Do not stop suddenly - taper gradually",
            "Use caution in elderly patients"
        ],
        "interactions": [
            "Alcohol - dangerous combination, can be fatal",
            "Opioids - increased risk of respiratory depression",
            "Antidepressants - may increase sedation",
            "Grapefruit juice - may increase drug levels"
        ],
        "contraindications": [
            "Acute narrow-angle glaucoma",
            "Severe respiratory depression",
            "Sleep apnea",
            "Allergy to benzodiazepines"
        ]
    },
    
    "SERTRALINE": {
        "generic_name": "Sertraline",
        "brand_names": ["Zoloft", "Lustral"],
        "therapeutic_class": "SSRI Antidepressant",
        "purpose": "Used to treat depression, anxiety disorders, obsessive-compulsive disorder, and post-traumatic stress disorder.",
        "dosage": {
            "adults": "25-200mg once daily. Start low and increase gradually.",
            "children": "25-200mg daily for pediatric OCD (6+ years)."
        },
        "side_effects": [
            "Nausea, diarrhea",
            "Headache, dizziness",
            "Insomnia or drowsiness",
            "Sexual side effects"
        ],
        "precautions": [
            "May take 4-6 weeks to see full effects",
            "Monitor for suicidal thoughts, especially in young adults",
            "Take at same time each day",
            "Do not stop suddenly"
        ],
        "interactions": [
            "MAO inhibitors - dangerous combination",
            "Blood thinners - increased bleeding risk",
            "NSAIDs - increased bleeding risk",
            "Other antidepressants - risk of serotonin syndrome"
        ],
        "contraindications": [
            "Use with MAO inhibitors",
            "Use with pimozide",
            "Uncontrolled narrow-angle glaucoma"
        ]
    },
    
    "GABAPENTIN": {
        "generic_name": "Gabapentin",
        "brand_names": ["Neurontin", "Gralise"],
        "therapeutic_class": "Anticonvulsant/Neuropathic Pain Agent",
        "purpose": "Used to treat seizures, neuropathic pain, and sometimes restless leg syndrome. Works by affecting nerve signals in the brain.",
        "dosage": {
            "adults": "300-3600mg daily divided into 2-3 doses. Start low and increase gradually.",
            "elderly": "Start with lower doses and adjust based on kidney function."
        },
        "side_effects": [
            "Drowsiness, dizziness",
            "Fatigue, coordination problems",
            "Swelling of hands and feet",
            "Memory and concentration problems"
        ],
        "precautions": [
            "Do not stop suddenly - may cause seizures",
            "Avoid alcohol",
            "Use caution when driving",
            "Dose adjustment needed in kidney disease"
        ],
        "interactions": [
            "Antacids - reduce gabapentin absorption",
            "Opioids - increased risk of respiratory depression",
            "Alcohol - increased sedation",
            "Morphine - increased gabapentin levels"
        ],
        "contraindications": [
            "Known allergy to gabapentin",
            "Severe kidney disease (dose adjustment required)"
        ]
    },
    
    "TRAMADOL": {
        "generic_name": "Tramadol",
        "brand_names": ["Ultram", "ConZip", "Ultracet"],
        "therapeutic_class": "Opioid Analgesic",
        "purpose": "Used to treat moderate to moderately severe pain. Works by changing how the brain perceives pain signals.",
        "dosage": {
            "adults": "50-100mg every 4-6 hours as needed. Maximum 400mg per day.",
            "elderly": "Start with lower doses and extend dosing intervals."
        },
        "side_effects": [
            "Nausea, vomiting",
            "Drowsiness, dizziness",
            "Constipation",
            "Risk of seizures with high doses"
        ],
        "precautions": [
            "Risk of addiction and dependence",
            "May lower seizure threshold",
            "Avoid alcohol",
            "Use caution in elderly patients"
        ],
        "interactions": [
            "MAO inhibitors - risk of serotonin syndrome",
            "SSRIs - increased risk of serotonin syndrome",
            "Alcohol - increased sedation and respiratory depression",
            "Warfarin - may increase bleeding risk"
        ],
        "contraindications": [
            "Severe respiratory depression",
            "Acute intoxication with alcohol or drugs",
            "Use with MAO inhibitors",
            "Children under 12 years"
        ]
    },
    
    "ALBUTEROL": {
        "generic_name": "Albuterol",
        "brand_names": ["ProAir", "Ventolin", "Proventil"],
        "therapeutic_class": "Beta-2 Agonist Bronchodilator",
        "purpose": "Used to treat and prevent bronchospasm in asthma and COPD. Opens airways by relaxing smooth muscles in the lungs.",
        "dosage": {
            "adults": "2 puffs every 4-6 hours as needed. For exercise-induced asthma: 2 puffs 15-30 minutes before exercise.",
            "children": "1-2 puffs every 4-6 hours as needed."
        },
        "side_effects": [
            "Rapid heartbeat, palpitations",
            "Nervousness, shakiness",
            "Headache",
            "Throat irritation"
        ],
        "precautions": [
            "Rinse mouth after use to prevent thrush",
            "Prime inhaler before first use",
            "Monitor for overuse (more than 2 canisters per month)",
            "Seek medical attention if symptoms worsen"
        ],
        "interactions": [
            "Beta-blockers - may reduce effectiveness",
            "MAO inhibitors - may increase cardiovascular effects",
            "Digoxin - may decrease digoxin levels",
            "Diuretics - may worsen low potassium"
        ],
        "contraindications": [
            "Allergy to albuterol or related compounds",
            "Uncontrolled arrhythmias",
            "Severe heart disease (use with caution)"
        ]
    },
    
    "LOSARTAN": {
        "generic_name": "Losartan",
        "brand_names": ["Cozaar", "Hyzaar"],
        "therapeutic_class": "Angiotensin Receptor Blocker (ARB)",
        "purpose": "Used to treat high blood pressure and protect kidneys in diabetic patients. Works by blocking angiotensin II receptors.",
        "dosage": {
            "adults": "25-100mg once daily for hypertension. 50mg once daily for diabetic nephropathy.",
            "elderly": "Start with 25mg once daily."
        },
        "side_effects": [
            "Dizziness, lightheadedness",
            "Upper respiratory infections",
            "Elevated potassium levels",
            "Rare: angioedema (swelling of face/throat)"
        ],
        "precautions": [
            "Monitor blood pressure and kidney function",
            "Monitor potassium levels",
            "Rise slowly from sitting/lying position",
            "Stay hydrated"
        ],
        "interactions": [
            "Potassium supplements - may cause high potassium",
            "NSAIDs - may reduce effectiveness and affect kidneys",
            "Lithium - may increase lithium levels",
            "ACE inhibitors - increased risk of low blood pressure"
        ],
        "contraindications": [
            "Pregnancy",
            "Bilateral renal artery stenosis",
            "History of angioedema with ARBs",
            "Severe liver disease"
        ]
    },
    
    "CYCLOBENZAPRINE": {
        "generic_name": "Cyclobenzaprine",
        "brand_names": ["Flexeril", "Amrix"],
        "therapeutic_class": "Muscle Relaxant",
        "purpose": "Used to treat muscle spasms and pain associated with acute musculoskeletal conditions. Works by blocking nerve impulses to muscles.",
        "dosage": {
            "adults": "5-10mg three times daily. Extended-release: 15-30mg once daily.",
            "elderly": "Start with 5mg three times daily."
        },
        "side_effects": [
            "Drowsiness, dizziness",
            "Dry mouth",
            "Fatigue, weakness",
            "Blurred vision"
        ],
        "precautions": [
            "Avoid alcohol and other sedatives",
            "Do not drive or operate machinery",
            "Use for short-term only (2-3 weeks)",
            "Use caution in elderly patients"
        ],
        "interactions": [
            "MAO inhibitors - dangerous combination",
            "Alcohol - increased sedation",
            "Tricyclic antidepressants - may increase side effects",
            "CNS depressants - increased sedation"
        ],
        "contraindications": [
            "Use with MAO inhibitors",
            "Recent heart attack",
            "Heart block or arrhythmias",
            "Hyperthyroidism"
        ]
    },
    
    "PANTOPRAZOLE": {
        "generic_name": "Pantoprazole",
        "brand_names": ["Protonix", "Tecta"],
        "therapeutic_class": "Proton Pump Inhibitor (PPI)",
        "purpose": "Used to treat gastroesophageal reflux disease (GERD), stomach ulcers, and Zollinger-Ellison syndrome.",
        "dosage": {
            "adults": "20-40mg once daily before breakfast for GERD. 40mg twice daily for ulcers.",
            "children": "Dosing based on weight for pediatric GERD."
        },
        "side_effects": [
            "Headache, diarrhea",
            "Nausea, abdominal pain",
            "Increased risk of bone fractures with long-term use",
            "Vitamin B12 deficiency with prolonged use"
        ],
        "precautions": [
            "Take before meals for best effect",
            "May mask symptoms of stomach cancer",
            "Monitor magnesium levels with long-term use",
            "Consider gradual discontinuation"
        ],
        "interactions": [
            "Clopidogrel - may reduce effectiveness",
            "Warfarin - may increase bleeding risk",
            "Atazanavir - reduced absorption",
            "Iron supplements - may reduce iron absorption"
        ],
        "contraindications": [
            "Allergy to pantoprazole or other PPIs",
            "Use with rilpivirine"
        ]
    },
    
    "MELOXICAM": {
        "generic_name": "Meloxicam",
        "brand_names": ["Mobic", "Vivlodex"],
        "therapeutic_class": "Nonsteroidal Anti-inflammatory Drug (NSAID)",
        "purpose": "Used to treat pain and inflammation associated with arthritis. Selective COX-2 inhibitor with fewer stomach side effects.",
        "dosage": {
            "adults": "7.5-15mg once daily. Start with lowest effective dose.",
            "elderly": "Start with 7.5mg once daily."
        },
        "side_effects": [
            "Stomach upset, heartburn",
            "Dizziness, headache",
            "Swelling of hands and feet",
            "Increased risk of heart attack or stroke"
        ],
        "precautions": [
            "Take with food to reduce stomach upset",
            "Monitor blood pressure and kidney function",
            "Use lowest effective dose for shortest duration",
            "Stay hydrated"
        ],
        "interactions": [
            "Blood thinners - increases bleeding risk",
            "ACE inhibitors - may reduce effectiveness",
            "Lithium - may increase lithium levels",
            "Methotrexate - may increase toxicity"
        ],
        "contraindications": [
            "Active bleeding or ulcers",
            "Severe heart failure",
            "Severe kidney disease",
            "Allergy to NSAIDs or aspirin"
        ]
    },
    
    "FLUOXETINE": {
        "generic_name": "Fluoxetine",
        "brand_names": ["Prozac", "Sarafem"],
        "therapeutic_class": "SSRI Antidepressant",
        "purpose": "Used to treat depression, obsessive-compulsive disorder, bulimia nervosa, and panic disorder.",
        "dosage": {
            "adults": "10-80mg once daily. Start with 10-20mg and increase gradually.",
            "children": "10-20mg daily for pediatric depression and OCD."
        },
        "side_effects": [
            "Nausea, headache",
            "Insomnia, nervousness",
            "Sexual dysfunction",
            "Weight loss"
        ],
        "precautions": [
            "May take 4-6 weeks to see full effects",
            "Monitor for suicidal thoughts",
            "Take in morning to avoid insomnia",
            "Long half-life - effects persist after stopping"
        ],
        "interactions": [
            "MAO inhibitors - dangerous combination",
            "Blood thinners - increased bleeding risk",
            "Tricyclic antidepressants - increased levels",
            "Phenytoin - increased phenytoin levels"
        ],
        "contraindications": [
            "Use with MAO inhibitors",
            "Use with pimozide or thioridazine",
            "Uncontrolled narrow-angle glaucoma"
        ]
    },
    
    "AZITHROMYCIN": {
        "generic_name": "Azithromycin",
        "brand_names": ["Zithromax", "Z-Pak", "Azithrocin"],
        "therapeutic_class": "Macrolide Antibiotic",
        "purpose": "Used to treat bacterial infections including respiratory tract infections, skin infections, ear infections, and sexually transmitted diseases.",
        "dosage": {
            "adults": "500mg on day 1, then 250mg daily for 4 days. Or 500mg daily for 3 days for some infections.",
            "children": "10mg per kg on day 1, then 5mg per kg for 4 days."
        },
        "side_effects": [
            "Nausea, vomiting, diarrhea",
            "Stomach upset, abdominal pain",
            "Headache, dizziness",
            "Rare: heart rhythm problems"
        ],
        "precautions": [
            "Complete full course of treatment",
            "Take on empty stomach or with food if upset occurs",
            "Monitor for heart rhythm changes",
            "Use caution in patients with heart conditions"
        ],
        "interactions": [
            "Warfarin - may increase bleeding risk",
            "Digoxin - may increase digoxin levels",
            "Ergot alkaloids - dangerous combination",
            "Antacids - may reduce absorption"
        ],
        "contraindications": [
            "Allergy to macrolide antibiotics",
            "History of cholestatic jaundice with azithromycin",
            "Severe liver disease"
        ]
    },
    
    "CLONAZEPAM": {
        "generic_name": "Clonazepam",
        "brand_names": ["Klonopin", "Rivotril"],
        "therapeutic_class": "Benzodiazepine",
        "purpose": "Used to treat seizure disorders, panic disorder, and anxiety. Works by enhancing GABA activity in the brain.",
        "dosage": {
            "adults": "0.5-2mg daily for seizures, 0.25-0.5mg twice daily for panic disorder.",
            "elderly": "Start with 0.25mg twice daily."
        },
        "side_effects": [
            "Drowsiness, fatigue",
            "Coordination problems, confusion",
            "Memory impairment",
            "Dependence with long-term use"
        ],
        "precautions": [
            "Avoid alcohol completely",
            "Do not drive or operate machinery",
            "Taper gradually when discontinuing",
            "Use lowest effective dose"
        ],
        "interactions": [
            "Alcohol - can be fatal combination",
            "Opioids - dangerous respiratory depression",
            "CNS depressants - increased sedation",
            "Phenytoin - may alter seizure control"
        ],
        "contraindications": [
            "Severe respiratory depression",
            "Acute narrow-angle glaucoma",
            "Severe liver disease",
            "Sleep apnea"
        ]
    },
    
    "DOXYCYCLINE": {
        "generic_name": "Doxycycline",
        "brand_names": ["Vibramycin", "Doryx", "Monodox"],
        "therapeutic_class": "Tetracycline Antibiotic",
        "purpose": "Used to treat bacterial infections, acne, malaria prevention, and Lyme disease. Also used for respiratory and skin infections.",
        "dosage": {
            "adults": "100mg twice daily or 200mg once daily. Varies by infection type.",
            "children": "2.2mg per kg twice daily (children over 8 years only)."
        },
        "side_effects": [
            "Nausea, vomiting, diarrhea",
            "Photosensitivity (increased sun sensitivity)",
            "Tooth discoloration in children",
            "Vaginal yeast infections"
        ],
        "precautions": [
            "Take with plenty of water",
            "Use sunscreen and avoid prolonged sun exposure",
            "Do not lie down for 30 minutes after taking",
            "Complete full course of treatment"
        ],
        "interactions": [
            "Antacids and iron - reduce absorption",
            "Warfarin - may increase bleeding risk",
            "Birth control pills - may reduce effectiveness",
            "Penicillin - may reduce penicillin effectiveness"
        ],
        "contraindications": [
            "Children under 8 years",
            "Pregnancy and breastfeeding",
            "Allergy to tetracyclines",
            "Severe liver disease"
        ]
    },
    
    "ESCITALOPRAM": {
        "generic_name": "Escitalopram",
        "brand_names": ["Lexapro", "Cipralex"],
        "therapeutic_class": "SSRI Antidepressant",
        "purpose": "Used to treat depression and generalized anxiety disorder. Works by increasing serotonin levels in the brain.",
        "dosage": {
            "adults": "10-20mg once daily. Start with 10mg and may increase after 1 week.",
            "elderly": "Start with 5mg once daily."
        },
        "side_effects": [
            "Nausea, headache",
            "Drowsiness or insomnia",
            "Sexual dysfunction",
            "Increased sweating"
        ],
        "precautions": [
            "May take 4-6 weeks for full effect",
            "Monitor for suicidal thoughts in young adults",
            "Take at same time each day",
            "Gradual tapering when discontinuing"
        ],
        "interactions": [
            "MAO inhibitors - dangerous combination",
            "Blood thinners - increased bleeding risk",
            "NSAIDs - increased bleeding risk",
            "Other serotonergic drugs - risk of serotonin syndrome"
        ],
        "contraindications": [
            "Use with MAO inhibitors",
            "Use with pimozide",
            "Known QT prolongation"
        ]
    },
    
    "LORAZEPAM": {
        "generic_name": "Lorazepam",
        "brand_names": ["Ativan", "Temesta"],
        "therapeutic_class": "Benzodiazepine",
        "purpose": "Used to treat anxiety disorders, insomnia, and seizures. Also used for pre-operative sedation.",
        "dosage": {
            "adults": "0.5-2mg 2-3 times daily for anxiety. 2-4mg at bedtime for insomnia.",
            "elderly": "Start with 0.5mg twice daily."
        },
        "side_effects": [
            "Sedation, drowsiness",
            "Dizziness, weakness",
            "Memory impairment",
            "Risk of dependence"
        ],
        "precautions": [
            "Avoid alcohol completely",
            "Short-term use only (2-4 weeks)",
            "Taper gradually when stopping",
            "Use caution in elderly"
        ],
        "interactions": [
            "Alcohol - potentially fatal combination",
            "Opioids - severe respiratory depression",
            "Sedatives - increased drowsiness",
            "Valproic acid - may increase lorazepam levels"
        ],
        "contraindications": [
            "Severe respiratory depression",
            "Sleep apnea",
            "Acute narrow-angle glaucoma",
            "Myasthenia gravis"
        ]
    },
    
    "MONTELUKAST": {
        "generic_name": "Montelukast",
        "brand_names": ["Singulair"],
        "therapeutic_class": "Leukotriene Receptor Antagonist",
        "purpose": "Used to treat asthma and allergic rhinitis. Helps prevent asthma attacks and reduce allergy symptoms.",
        "dosage": {
            "adults": "10mg once daily in evening for asthma. 10mg once daily anytime for allergies.",
            "children": "4-5mg once daily depending on age (2-14 years)."
        },
        "side_effects": [
            "Headache, stomach upset",
            "Dizziness, fatigue",
            "Mood changes, depression (rare)",
            "Sleep disturbances"
        ],
        "precautions": [
            "Monitor for mood changes and depression",
            "Not for acute asthma attacks",
            "Continue other asthma medications as prescribed",
            "Report any behavioral changes"
        ],
        "interactions": [
            "Phenobarbital - may reduce montelukast levels",
            "Rifampin - may reduce effectiveness",
            "Gemfibrozil - may increase montelukast levels"
        ],
        "contraindications": [
            "Known allergy to montelukast",
            "Severe liver disease"
        ]
    },
    
    "NAPROXEN": {
        "generic_name": "Naproxen",
        "brand_names": ["Aleve", "Naprosyn", "Anaprox"],
        "therapeutic_class": "Nonsteroidal Anti-inflammatory Drug (NSAID)",
        "purpose": "Used to treat pain, inflammation, and fever. Effective for arthritis, muscle pain, headaches, and menstrual cramps.",
        "dosage": {
            "adults": "220-440mg every 8-12 hours. Maximum 660mg per day for OTC use.",
            "prescription": "250-500mg twice daily."
        },
        "side_effects": [
            "Stomach upset, heartburn",
            "Nausea, diarrhea",
            "Dizziness, headache",
            "Increased risk of heart attack or stroke"
        ],
        "precautions": [
            "Take with food to reduce stomach upset",
            "Use lowest effective dose for shortest time",
            "Monitor blood pressure and kidney function",
            "Stay hydrated"
        ],
        "interactions": [
            "Blood thinners - increased bleeding risk",
            "ACE inhibitors - may reduce effectiveness",
            "Lithium - may increase lithium levels",
            "Methotrexate - may increase toxicity"
        ],
        "contraindications": [
            "Active stomach ulcers or bleeding",
            "Severe heart failure",
            "Severe kidney disease",
            "Allergy to NSAIDs"
        ]
    },
    
    "OXYCODONE": {
        "generic_name": "Oxycodone",
        "brand_names": ["OxyContin", "Percocet", "Roxicodone"],
        "therapeutic_class": "Opioid Analgesic",
        "purpose": "Used to treat moderate to severe pain. Often combined with acetaminophen (Percocet) or aspirin.",
        "dosage": {
            "adults": "5-15mg every 4-6 hours as needed for immediate-release. Extended-release varies.",
            "elderly": "Start with lower doses and extend intervals."
        },
        "side_effects": [
            "Drowsiness, dizziness",
            "Nausea, vomiting, constipation",
            "Respiratory depression",
            "High risk of addiction and dependence"
        ],
        "precautions": [
            "High risk of addiction - use exactly as prescribed",
            "Avoid alcohol completely",
            "Do not crush or break extended-release tablets",
            "Store securely away from others"
        ],
        "interactions": [
            "Alcohol - can be fatal",
            "Benzodiazepines - dangerous respiratory depression",
            "MAO inhibitors - dangerous combination",
            "CNS depressants - increased sedation"
        ],
        "contraindications": [
            "Severe respiratory depression",
            "Acute or severe asthma",
            "Paralytic ileus",
            "Children under 11 years (extended-release)"
        ]
    },
    
    "SIMVASTATIN": {
        "generic_name": "Simvastatin",
        "brand_names": ["Zocor", "Simvacor"],
        "therapeutic_class": "HMG-CoA Reductase Inhibitor (Statin)",
        "purpose": "Used to lower cholesterol and triglycerides, reducing risk of heart disease and stroke.",
        "dosage": {
            "adults": "10-80mg once daily in evening. Usually start with 20mg.",
            "elderly": "Start with 10mg once daily."
        },
        "side_effects": [
            "Muscle pain or weakness",
            "Liver enzyme elevation",
            "Headache, nausea",
            "Rare: rhabdomyolysis (severe muscle breakdown)"
        ],
        "precautions": [
            "Monitor liver function tests",
            "Report any unexplained muscle pain",
            "Avoid grapefruit juice",
            "Use effective contraception if childbearing age"
        ],
        "interactions": [
            "Grapefruit juice - increases drug levels",
            "Warfarin - may increase bleeding risk",
            "Certain antibiotics - increased muscle toxicity risk",
            "Amiodarone - dose limitation required"
        ],
        "contraindications": [
            "Active liver disease",
            "Pregnancy and breastfeeding",
            "Concurrent use with certain antifungals",
            "Unexplained elevated liver enzymes"
        ]
    },
    
    "TRAZODONE": {
        "generic_name": "Trazodone",
        "brand_names": ["Desyrel", "Oleptro"],
        "therapeutic_class": "Atypical Antidepressant",
        "purpose": "Used to treat depression and insomnia. Often prescribed off-label for sleep due to sedating effects.",
        "dosage": {
            "adults": "50-300mg daily for depression. 25-100mg at bedtime for sleep.",
            "elderly": "Start with 25mg daily."
        },
        "side_effects": [
            "Drowsiness, dizziness",
            "Dry mouth, nausea",
            "Blurred vision, constipation",
            "Rare: priapism (prolonged erection)"
        ],
        "precautions": [
            "Take with food to improve absorption",
            "May cause dizziness - rise slowly",
            "Monitor for suicidal thoughts",
            "Seek immediate help for prolonged erection"
        ],
        "interactions": [
            "MAO inhibitors - dangerous combination",
            "Blood thinners - may increase bleeding risk",
            "CNS depressants - increased sedation",
            "CYP3A4 inhibitors - may increase trazodone levels"
        ],
        "contraindications": [
            "Use with MAO inhibitors",
            "Recovery phase of myocardial infarction",
            "Known QT prolongation"
        ]
    },
    
    "WARFARIN": {
        "generic_name": "Warfarin",
        "brand_names": ["Coumadin", "Jantoven"],
        "therapeutic_class": "Anticoagulant",
        "purpose": "Used to prevent blood clots in conditions like atrial fibrillation, deep vein thrombosis, and pulmonary embolism.",
        "dosage": {
            "adults": "2-10mg daily. Dose individualized based on INR blood tests.",
            "elderly": "Start with lower doses."
        },
        "side_effects": [
            "Bleeding (major concern)",
            "Bruising easily",
            "Hair loss",
            "Skin necrosis (rare)"
        ],
        "precautions": [
            "Regular INR monitoring required",
            "Maintain consistent vitamin K intake",
            "Avoid activities with high bleeding risk",
            "Carry medical alert identification"
        ],
        "interactions": [
            "Many medications affect warfarin - always inform doctors",
            "Vitamin K foods - may reduce effectiveness",
            "Antibiotics - may increase bleeding risk",
            "NSAIDs - significantly increase bleeding risk"
        ],
        "contraindications": [
            "Active bleeding",
            "Pregnancy",
            "Severe liver disease",
            "Recent surgery or trauma"
        ]
    },
    
    "ZOLPIDEM": {
        "generic_name": "Zolpidem",
        "brand_names": ["Ambien", "Intermezzo", "Zolpimist"],
        "therapeutic_class": "Sedative-Hypnotic",
        "purpose": "Used for short-term treatment of insomnia. Helps with falling asleep and staying asleep.",
        "dosage": {
            "adults": "5-10mg immediately before bedtime. Women: 5mg, Men: 5-10mg.",
            "elderly": "5mg immediately before bedtime."
        },
        "side_effects": [
            "Drowsiness, dizziness",
            "Memory problems, confusion",
            "Sleep-walking, sleep-eating",
            "Next-day impairment"
        ],
        "precautions": [
            "Use for short-term only (7-10 days)",
            "Take only when able to sleep 7-8 hours",
            "Avoid alcohol completely",
            "Do not drive next day if feeling drowsy"
        ],
        "interactions": [
            "Alcohol - dangerous combination",
            "CNS depressants - increased sedation",
            "Rifampin - may reduce effectiveness",
            "Ketoconazole - may increase zolpidem levels"
        ],
        "contraindications": [
            "Severe respiratory depression",
            "Sleep apnea",
            "Severe liver disease",
            "Myasthenia gravis"
        ]
    }
}
