CLAIMCLEAR SAMPLE DATA (100% FICTIONAL — FOR TESTING & DEMO ONLY)
=================================================================

Inside this ZIP are two complete test cases:

1. Case1_Aarav_Sharma_Appendicitis_PartialDenial/
   - Tests: Partial rejection, missing documents (Red/Yellow), room rent cap
     (INR 7,500 vs INR 5,000/day), non-payable consumables (INR 3,200),
     Denial Analyzer, and Appeal Letter Generator.
   - Files: 01_Health_Insurance_Policy.pdf (3 pages), 02_Hospital_Bill.pdf,
     03_Discharge_Summary.pdf, 04_Insurance_Rejection_Letter.pdf.
   - Note: Claim Form, Prescription, and USG Report are intentionally omitted
     so the Document Completeness Checker flags them as missing.

2. Case2_Priya_Nair_Dengue_CompleteClaim/
   - Tests: A clean, complete claim with all 6 required documents present,
     active consumables rider, and room rent within policy limits.
   - Bonus: Includes 04_Prescription_Scanned_Image.png to test the JPG/PNG
     image uploader (uses Gemini OCR when a real API key is added).

3. sample_claims_metadata.csv
   - Copy-paste values for the "Claim & Patient Details" form in ClaimClear.

HOW TO TEST IN CLAIMCLEAR:
1. Open ClaimClear in your browser (http://localhost:8501).
2. Go to "New Claim Review" in the sidebar.
3. Enter the Claim Ref & Patient details from sample_claims_metadata.csv.
4. Upload each PDF under its matching Document Category and click "Extract & Attach Document".
5. Click "Run Full AI Pre-check" and explore Policy Coverage, Document Checker,
   Billing Review, Denial Analyzer, and Appeal Generator.
   (Turn OFF "Demo Mode" in the sidebar and add your GEMINI_API_KEY in .env
    if you want live AI analysis on these uploaded PDFs.)
