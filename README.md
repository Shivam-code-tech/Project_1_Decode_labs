# DecodeLabs Data Analytics Internship - Project 1

## 📌 Project Overview
Welcome to the foundation phase of the DecodeLabs Data Analytics program. **Project 1** focuses entirely on **Data Cleaning & Preparation**, prioritizing **Data Integrity** over advanced dashboarding or modeling. 

Before extracting business intelligence, a data analyst must master the ability to scrub messy, raw organizational records into a single, reliable source of truth. This project implements a fully automated data transformation pipeline using Python and `pandas` to achieve a verified **0% Error Rate** on unique keys and standardized dates.

---

## 🗺️ Internship Implementation Roadmap
The project is executed across three mandatory validation gates to transform raw transactional records into production-ready data assets:

1. **Phase 1: Strategic Imputation (Handling Gaps):** Missing operational inputs are filled logically using statistical metrics (Mean/Median/Mode) instead of blind row deletion, preserving maximum statistical power.
2. **Phase 2: The Integrity Audit (One Truth, One Record):** Identifying and eliminating duplicate transactions to ensure unique identifiers are perfectly distinct.
3. **Phase 3: Speak One Language (Standardization):** Standardizing formatting variants to strict ISO 8601 rules, enforcing trailing text trimming, and setting consistent decimal precision bounds.

---

## 📊 Dataset Specifications & Integrity Audit
The assigned corporate dataset contains the following attributes:
* **Total Records:** 1,200 transactional orders.
* **Primary Key:** `OrderID` (Validated to ensure a 0% duplicate collision rate).
* **Missing Value Profile:** The `CouponCode` metric was identified as having exactly **309 missing null items**. All other columns are fully populated.

### 📝 The Artifact Change Log (Verification Gate)
As explicitly required on Page 12 of the DecodeLabs Training Kit, this registry ledger documents every transformation executed by our pipeline script:

| Change ID | Feature / Column | Objective | Transformation Action & Logic Applied | Statistical / Structural Impact | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CR001** | `CouponCode` | Phase 1: Imputation | Isolated 309 null items. Filled blank string spaces with a uniform categorical placeholder string `"NONE"`. | Safely preserved 100% of rows (1,200 records) without distribution bias. | **Resolved** |
| **CR002** | `OrderID` | Phase 2: Duplicate Audit | Ran lookup checks using `.drop_duplicates(subset=['OrderID'])`. | Confirmed unique transactions. Duplicate ID error rate sits at `0%`. | **Resolved** |
| **CR003** | `Date` | Phase 3: Standardization | Cast varied timeline markers via `pd.to_datetime()`. | Normalized entries into strict **ISO 8601 Compliant** (`YYYY-MM-DD`) layouts. | **Resolved** |
| **CR004** | Text Columns | Phase 3: Standardization | Cleaned fields (`Product`, `PaymentMethod`, `OrderStatus`, `ReferralSource`) using `.str.strip()`. | Removed trailing space anomalies and standardized text groupings. | **Resolved** |
| **CR005** | Numeric fields | Phase 3: Standardization | Addressed financial floating structures (`UnitPrice`, `TotalPrice`) via `.round(2)`. | Standardized database parameters to a strict 2-decimal precision layout. | **Resolved** |

---
**Note**: All required files, datasets and code are already uploaded in this respositary(Project_1_Decode_labs)


