
# AllerSense – Integration Data Contract

## 1. Purpose
This document defines the proposed data format for communication between the frontend, OCR and allergen detection modules.

## 2. Frontend Input
The frontend provides:
- Uploaded food-label image
- User name
- Selected allergies

## 3. OCR Module Output (Proposed)

```python
ocr_result = {
    "extracted_text": "",
    "ingredients": [],
    "ocr_status": "success"
}
```

Possible OCR statuses:
- success
- partial
- failed

## 4. Allergen Detection Output (Proposed)

```python
detection_result = {
    "matched_allergens": [],
    "status": "no_match_found",
    "warnings": []
}
```

Possible detection statuses:
- potential_allergen_match
- no_match_found
- analysis_failed

## 5. Frontend Output
The frontend should display:
- Extracted ingredient text
- Detected ingredients
- Potential allergen matches
- Warnings and analysis status

## 6. Integration Status

- Frontend: Implemented
- Image processing and OCR: Developed separately; integration pending
- Allergen detection: Integration pending
- End-to-end testing: Pending

## 7. Important Note
These formats are preliminary. They must be reviewed and agreed upon by all three team members before implementation.
