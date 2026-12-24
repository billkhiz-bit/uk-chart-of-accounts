# Changelog

## 0.1.4 (24 December 2026)

Corrections, checked against GOV.UK on the day of release.

- **CT600 boxes.** 29 accounts named boxes that aren't on HMRC's current form (42, 43, 44, 46, 47, 79 and 86). Income, tax, loan and donation accounts now carry the right box. Depreciation, entertaining and trade interest paid have `hmrc_box=None`, because they are dealt with in the tax computation.
- **Directors' loans (2301).** S455 tax can apply to loans below 15,000: that exemption only covers full-time directors or employees without a material interest. The rate is 35.75% on loans made from 6 April 2026.
- **Statutory pay (7011).** Small Employers' Relief is 109%.
- **Leasehold property (11).** Now exempt by default, not standard rated: a commercial lease is only standard rated if the landlord has opted to tax. A developer's first long lease of a new home is zero-rated on the premium or first rent payment.
- **Freehold property (10).** Also exempt by default. It is standard rated if the seller has opted to tax or the commercial building is under 3 years old, and a developer's first sale of a new home is zero-rated.
- **Entertaining (7403, 7404).** The notes now say staff entertaining is normally deductible.
- **Company cars and fuel (50, 7300).** Both belong under 'Cars and car fuel' on the P11D.
- **Water (7102).** Standard rated for industrial customers.
- **Imports (5001).** Goods from the EU are imports. Boxes 2 and 9 are for Northern Ireland only.
- **Travel (7400).** Airline fares are zero-rated, not standard rated.
- **MOT tests (7301, 7304).** The test fee is outside the scope of VAT, up to the statutory maximum.
- **Doubtful debts (1106, 8102).** Companies can normally deduct an impairment loss before write-off, but not a general provision.
- **VAT payment (2202).** Corrected the Direct Debit collection date.
- **Version.** `uk_coa.__version__` said 0.1.2 in the 0.1.3 release. It now matches the package.
- New tests fail if a box isn't on the form, or if the two version numbers differ.
