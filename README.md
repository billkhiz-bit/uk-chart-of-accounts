# uk-chart-of-accounts

[![PyPI version](https://img.shields.io/pypi/v/uk-chart-of-accounts)](https://pypi.org/project/uk-chart-of-accounts/)
[![Python versions](https://img.shields.io/pypi/pyversions/uk-chart-of-accounts)](https://pypi.org/project/uk-chart-of-accounts/)
[![License: MIT](https://img.shields.io/badge/licence-MIT-blue.svg)](https://github.com/billkhiz-bit/uk-chart-of-accounts/blob/master/LICENSE)

Machine-readable UK Chart of Accounts for Python. 166 standard nominal codes with account types, VAT treatments, and HMRC box mappings.

## Why this exists

There is no well-maintained, machine-readable UK Chart of Accounts on PyPI. US-centric libraries exist, but UK accounting has different nominal code ranges, VAT treatments (standard, reduced, zero-rated, exempt, outside scope), and HMRC-specific box mappings (CT600, VAT Return, FPS/RTI, CIS). This library fills that gap. It is aimed at developers building UK accounting tools, bookkeeping automation, and AI-powered transaction categorisation.

## Install

```bash
pip install uk-chart-of-accounts
```

## Quick start

```python
from uk_coa import ChartOfAccounts, AccountType, VatRate

coa = ChartOfAccounts()

# Look up by code
account = coa.get(7602)
account.name          # "Accountancy Fees"
account.type          # AccountType.OVERHEAD
account.vat           # VatRate.STANDARD
account.vat_rate_pct  # 0.20
account.description   # Plain-English notes, incl. VAT nuance (see below)
account.debit_increase  # True (expenses increase on debit side)

# Search
coa.search("insurance")           # All accounts with "insurance" in the name
coa.by_type(AccountType.INCOME)   # All income accounts
coa.by_vat(VatRate.EXEMPT)        # All VAT-exempt accounts
coa.by_tag("motor")               # All motor-related accounts
coa.code_range(7000, 7012)        # Payroll overheads

# Convenience
coa.expenses()                    # Direct expenses + overheads
coa.income_accounts()             # All income codes
coa.balance_sheet_accounts()      # Assets, liabilities, equity
coa.profit_and_loss_accounts()    # Income, expenses

# Export for LLM prompts
context = coa.to_prompt_context()
# or filter: coa.to_prompt_context(types=[AccountType.OVERHEAD])

# Export as dict (JSON-serialisable)
data = coa.to_dict()
```

## Descriptions

Every one of the 166 accounts carries a plain-English description, and they
record the reasoning rather than restating the name:

```python
coa.get(7602).description
# "Bookkeeping, year-end accounts preparation, and corporation tax return
#  work. Standard rated with VAT reclaimable. Personal tax work for
#  directors is not deductible against company profits."

coa.get(10).description
# "Exempt unless the seller has opted to tax or the commercial building is new
#  (under 3 years old), when it is standard rated (20%). A developer's first
#  sale of a new home, or of one converted from a non-residential building, is
#  zero-rated; other residential sales are exempt."
```

## LLM prompt export

`to_prompt_context()` emits the chart as text you can drop straight into a
model's context:

```text
UK Chart of Accounts
========================================


## Overhead
  7000: Gross Wages [outside_scope]
  7001: Directors Salaries [outside_scope]
  7002: Directors Remuneration [outside_scope]
  7003: Staff Salaries [outside_scope]
  7004: Wages - Regular [outside_scope]
  7005: Wages - Casual [outside_scope]
  ...
```

Pass `types=` to keep the context small. The full chart is roughly 6,700
characters; overheads alone are roughly 3,100. Descriptions are not included
in this export, so read them from `account.description` where you need them.

## What's included

- **166 nominal codes** - the standard UK chart (Fixed Assets through Control accounts)
- **10 account types** - with double-entry rules (debit/credit increase direction)
- **VAT treatments** - Standard (20%), Reduced (5%), Zero-rated, Exempt, Outside Scope
- **HMRC box mappings** - CT600, VAT Return, FPS/RTI references where applicable. CT600 boxes follow HMRC's April 2026 form
- **Descriptions** - all 166 accounts, carrying the VAT reasoning rather than restating the name
- **Tags** - searchable labels (motor, payroll, premises, insurance, etc.)
- **LLM export** - `to_prompt_context()` formats the chart for AI/LLM prompts
- **Zero dependencies** - pure Python, stdlib only

## Account types

| Type | Debit increases? | Statement |
|------|-----------------|-----------|
| Fixed Asset | Yes | Balance Sheet |
| Current Asset | Yes | Balance Sheet |
| Current Liability | No | Balance Sheet |
| Long-Term Liability | No | Balance Sheet |
| Equity | No | Balance Sheet |
| Income | No | Profit & Loss |
| Direct Expense | Yes | Profit & Loss |
| Overhead | Yes | Profit & Loss |
| Tax | Yes | Profit & Loss |
| Control | Yes | Balance Sheet |

## VAT treatments

| Treatment | Rate | Example codes |
|-----------|------|---------------|
| Standard | 20% | Most expenses, sales |
| Reduced | 5% | Domestic fuel/power |
| Zero-rated | 0% | Books, water |
| Exempt | - | Insurance, bank charges, rent, Royal Mail postage |
| Outside Scope | - | Wages, taxes, depreciation |

## Contributing

PRs welcome, particularly for:
- Additional HMRC box mappings
- VAT treatment corrections
- Description refinements where HMRC guidance has moved on
- Industry-specific code extensions

See [CONTRIBUTING.md](CONTRIBUTING.md) for setup instructions and guidelines.

## Licence

MIT
