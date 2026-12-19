DEMO_METADATA = {
    "claim_ref": "CLM-2026-DEMO-104",
    "patient_alias": "Aarav Sharma (ID: PT-8821)",
    "insurer_name": "CareShield Health Insurance Ltd.",
    "hospital_name": "GreenValley Multispeciality Hospital, Bengaluru",
    "policy_number": "CSH-IND-994821",
}

DEMO_DOCUMENTS = {
    "Health Insurance Policy": {
        "filename": "CareShield_Silver_Policy_2025.pdf",
        "text": (
            "[Page 1] Policyholder: Aarav Sharma. Policy No: CSH-IND-994821. "
            "Policy Start Date: 15-Jan-2025. Sum Insured: INR 5,00,000. Plan: CareShield Silver.\n"
            "[Page 4] Section 3.1 Room Rent Limit: Up to 1% of Sum Insured per day (INR 5,000/day) "
            "for standard single private room. Proportionate deductions apply if a higher room is chosen.\n"
            "[Page 6] Section 4.1 Initial Waiting Period: 30 days from policy inception for non-accidental illness.\n"
            "[Page 7] Section 4.2 Specific Disease Waiting Period: 24 months for hernia, cataract, "
            "gallbladder stones (cholelithiasis), and joint replacement.\n"
            "[Page 9] Section 5 Exclusions: Non-medical consumables (gloves, wipes, cotton, admission kit), "
            "cosmetic procedures, and vitamins/supplements not part of primary treatment."
        ),
    },
    "Hospital Bill": {
        "filename": "GreenValley_Final_Bill_8821.pdf",
        "text": (
            "[Page 1] Final Hospital Bill - Bill No: GVH-77412. Patient: Aarav Sharma. "
            "Admission: 10-Nov-2026 | Discharge: 13-Nov-2026 (3 Days).\n"
            "1. Deluxe Private Room (3 days x INR 7,500) = INR 22,500\n"
            "2. Laparoscopic Appendectomy Surgery Charges = INR 48,000\n"
            "3. Anaesthesia Charges = INR 12,000\n"
            "4. Surgeon Fee (Dr. Meera Nair) = INR 25,000\n"
            "5. Pharmacy & Consumables (includes gloves, cotton, admission kit INR 3,200) = INR 14,500\n"
            "6. Lab & Ultrasound Diagnostics = INR 6,800\n"
            "Total Billed Amount: INR 1,28,800. (Note: Itemized pharmacy break-up sheet not attached.)"
        ),
    },
    "Discharge Summary": {
        "filename": "GreenValley_Discharge_8821.pdf",
        "text": (
            "[Page 1] Discharge Summary. Patient: Aarav Sharma, Age 31/M. "
            "DOA: 10-Nov-2026, DOD: 13-Nov-2026.\n"
            "Diagnosis: Acute Appendicitis (ICD-10 code noted on header: K35.80).\n"
            "Procedure: Emergency Laparoscopic Appendectomy performed on 10-Nov-2026.\n"
            "Course in Hospital: Presented with acute right lower quadrant abdominal pain and fever. "
            "USG abdomen confirmed acute appendicitis. Post-operative recovery was uneventful."
        ),
    },
    "Insurance Rejection Letter": {
        "filename": "CareShield_Denial_Notice_104.pdf",
        "text": (
            "[Page 1] Claim Denial / Query Notice. Claim No: CLM-2026-DEMO-104. "
            "Insurer: CareShield Health Insurance Ltd.\n"
            "Decision: Claim Partially Rejected / Put on Hold.\n"
            "Stated Reasons:\n"
            "1. Missing original itemized pharmacy bills and signed Claim Form Part B.\n"
            "2. Pre-authorization/waiting period clarification requested: Verify condition is not a "
            "24-month listed specific illness under Section 4.2.\n"
            "3. Non-payable consumables (INR 3,200) deducted under Section 5.\n"
            "4. Room rent exceeded INR 5,000/day limit (Section 3.1); proportionate deduction pending."
        ),
    },
}

DEMO_ANALYSIS = {
    "policy": {
        "overall_status": "Partially Covered - Needs Human Review",
        "verified_facts": [
            "Policy active since 15-Jan-2025; Sum Insured INR 5,00,000 (Policy, Page 1).",
            "Room rent limit is 1% of Sum Insured = INR 5,000/day (Policy, Page 4).",
            "Initial waiting period of 30 days has passed before 10-Nov-2026 admission (Policy, Page 6).",
            "Non-medical consumables are excluded under Section 5 (Policy, Page 9).",
        ],
        "exclusions_and_limits": [
            "Room Rent Cap: INR 5,000/day (Deluxe Room billed at INR 7,500/day).",
            "Consumables: Gloves, wipes, cotton, and admission kit excluded (INR 3,200).",
            "Specific Disease Waiting Period (24 months): Hernia, cataract, gallbladder stones, joint replacement.",
        ],
        "waiting_period_check": (
            "30-day initial waiting period is satisfied. Acute Appendicitis is NOT listed among "
            "the 24-month specific diseases shown in Section 4.2 (Policy, Page 7), though full policy "
            "schedule verification by a human reviewer is recommended."
        ),
        "missing_or_unclear": [
            "Full policy pages 2-3, 5, and 8 are not present to confirm whether appendicitis appears elsewhere.",
            "Whether a 'Consumables Cover' rider was purchased is not stated.",
        ],
        "ai_suggestions": [
            "Clarify to the TPA that Acute Appendicitis is an emergency procedure and not listed in Section 4.2.",
            "Confirm proportionate deduction impact on surgeon and OT charges with the hospital billing desk.",
        ],
    },
    "documents": {
        "summary": "4 of 6 standard/related documents provided. Missing Claim Form, Prescription, and Diagnostic Report.",
        "items": [
            {"document": "Health Insurance Policy", "status": "Green", "state": "Received", "note": "CareShield_Silver_Policy_2025.pdf loaded."},
            {"document": "Hospital Bill", "status": "Yellow", "state": "Needs Correction", "note": "Itemized pharmacy break-up sheet is missing (Bill, Page 1)."},
            {"document": "Discharge Summary", "status": "Green", "state": "Received", "note": "Signed clinical summary with diagnosis K35.80."},
            {"document": "Claim Form", "status": "Red", "state": "Missing", "note": "Signed Claim Form Part A & Part B required."},
            {"document": "Diagnostic Report", "status": "Red", "state": "Missing", "note": "USG Abdomen report referenced in Discharge Summary is not uploaded."},
            {"document": "Prescription", "status": "Yellow", "state": "Needs Verification", "note": "Doctor admission/discharge prescription not uploaded."},
            {"document": "Insurance Rejection Letter", "status": "Green", "state": "Received", "note": "Denial notice uploaded for appeal analysis."},
        ],
    },
    "billing": {
        "overall_risk": "Medium",
        "flagged_items": [
            {
                "item": "Deluxe Private Room (3 days x INR 7,500 = INR 22,500)",
                "source": "Hospital Bill, Page 1",
                "issue": "Exceeds policy room rent cap of INR 5,000/day by INR 2,500/day.",
                "why_human_review": "May trigger proportionate deductions under Policy Section 3.1.",
            },
            {
                "item": "Pharmacy & Consumables (INR 14,500)",
                "source": "Hospital Bill, Page 1",
                "issue": "Lump-sum entry; includes INR 3,200 non-medical consumables and lacks itemized break-up.",
                "why_human_review": "Insurer needs line-item pharmacy invoice to approve payable medicines (INR 11,300).",
            },
            {
                "item": "ICD-10 Code K35.80 vs. Procedure",
                "source": "Discharge Summary, Page 1",
                "issue": "Header lists K35.80 (Acute Appendicitis) matching Laparoscopic Appendectomy; no procedure code on bill.",
                "why_human_review": "Hospital medical coder should verify if insurer requires explicit surgical code on final bill.",
            },
        ],
        "missing_info": [
            "Itemized pharmacy invoice with batch/GST details.",
            "Payment receipt for INR 1,28,800 (if reimbursement claim).",
        ],
    },
    "denial": {
        "stated_reasons": [
            "Missing original itemized pharmacy bills and signed Claim Form Part B.",
            "Waiting period clarification under Section 4.2 (24-month specific illness).",
            "Non-payable consumables (INR 3,200) under Section 5.",
            "Room rent cap exceeded (INR 7,500/day vs INR 5,000/day under Section 3.1).",
        ],
        "plain_english": (
            "The insurer has not permanently rejected the entire treatment—it paused the claim because "
            "some paperwork is missing (itemized medicine bill and Claim Form Part B), wants confirmation "
            "that appendicitis is not subject to the 2-year waiting period, and plans to deduct excluded "
            "consumables and excess room rent."
        ),
        "relevant_clauses": [
            "Section 3.1 (Policy, Page 4) – Room rent cap of INR 5,000/day.",
            "Section 4.2 (Policy, Page 7) – 24-month specific disease waiting period.",
            "Section 5 (Policy, Page 9) – Exclusion of non-medical consumables.",
        ],
        "supporting_docs_needed": [
            "Signed Claim Form Part A & Part B.",
            "Itemized pharmacy break-up bill from GreenValley Hospital.",
            "USG Abdomen report confirming emergency Acute Appendicitis.",
            "Brief treating-doctor certificate confirming emergency admission.",
        ],
        "next_steps": [
            "Collect the missing 3 documents from the hospital billing desk.",
            "Use the Appeal Generator to draft a polite reconsideration letter clarifying Section 4.2.",
            "Accept standard INR 3,200 consumable exclusion unless a rider exists, and verify room rent calculation.",
            "Have the patient/hospital TPA verify and sign before submitting to CareShield.",
        ],
    },
}
