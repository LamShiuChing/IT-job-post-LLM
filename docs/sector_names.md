# Indeed Sector Names by Country (snapshot 2026-04-19)

Source: Indeed Hiring Lab `job_postings_tracker` repository
(`https://github.com/hiring-lab/job_postings_tracker`, branch `master`).

The sector label lives in the `display_name` column of the raw CSV. The
numeric value we track lives in `indeed_job_postings_index`. A `variable`
column distinguishes `new postings` vs `total postings` rows for the same
`(date, display_name)` pair.

## Exact sector labels per country

We use three canonical categories for the chart:

| Canonical label | Concept                             | Used in Task 3 map |
|-----------------|-------------------------------------|--------------------|
| `software_dev`  | IT / software hiring                | yes                |
| `nursing`       | Healthcare, LLM-immune control #1   | yes                |
| `retail`        | Customer-facing, LLM-immune control #2 | yes             |

Indeed `display_name` values per country:

| Country | software_dev         | nursing | retail |
|---------|----------------------|---------|--------|
| US      | Software Development | Nursing | Retail |
| UK      | Software Development | Nursing | Retail |
| CA      | Software Development | Nursing | Retail |
| DE      | Software Development | Nursing | Retail |

All four countries use these three English labels verbatim. No substitutions
required. `Retail` was chosen over `Construction` and `Civil Engineering`
because it is present in every country's taxonomy and is the least
LLM-exposed of the available common sectors (Civil Engineering is
tech-adjacent; Construction is absent from the US taxonomy).

## Value column

Numeric column name in raw CSV: `indeed_job_postings_index`

Additional raw columns (same across all four countries):
`date, jobcountry, indeed_job_postings_index, variable, display_name`

The `variable` column takes two values: `new postings` and `total postings`.
Downstream (Task 4) will need to filter to one of these before aggregating.

## Raw sector lists

### US (38 sectors)
- Accounting
- Administrative Assistance
- Architecture
- Arts & Entertainment
- Banking & Finance
- Civil Engineering
- Cleaning & Sanitation
- Community & Social Service
- Customer Service
- Data & Analytics
- Education & Instruction
- Electrical Engineering
- Food Preparation & Service
- Hospitality & Tourism
- Human Resources
- IT Infrastructure, Operations & Support
- IT Systems & Solutions
- Industrial Engineering
- Installation & Maintenance
- Legal
- Loading & Stocking
- Logistic Support
- Management
- Marketing
- Media & Communications
- Medical Information
- Medical Technician
- Nursing
- Personal Care & Home Health
- Pharmacy
- Physicians & Surgeons
- Production & Manufacturing
- Project Management
- Retail
- Sales
- Scientific Research & Development
- Security & Public Safety
- Software Development

### UK (46 sectors)
- Accounting
- Administrative Assistance
- Architecture
- Arts & Entertainment
- Banking & Finance
- Civil Engineering
- Cleaning & Sanitation
- Community & Social Service
- Construction
- Customer Service
- Data & Analytics
- Dental
- Driving
- Education & Instruction
- Electrical Engineering
- Food Preparation & Service
- Hospitality & Tourism
- Human Resources
- IT Infrastructure, Operations & Support
- IT Systems & Solutions
- Industrial Engineering
- Installation & Maintenance
- Insurance
- Legal
- Loading & Stocking
- Logistic Support
- Management
- Marketing
- Media & Communications
- Medical Information
- Medical Technician
- Nursing
- Personal Care & Home Health
- Pharmacy
- Physicians & Surgeons
- Production & Manufacturing
- Project Management
- Real Estate
- Retail
- Sales
- Scientific Research & Development
- Security & Public Safety
- Social Science
- Software Development
- Therapy
- Veterinary

### CA (44 sectors)
- Accounting
- Administrative Assistance
- Agriculture & Forestry
- Architecture
- Arts & Entertainment
- Aviation
- Beauty & Wellness
- Childcare
- Civil Engineering
- Cleaning & Sanitation
- Community & Social Service
- Construction
- Customer Service
- Data & Analytics
- Education & Instruction
- Electrical Engineering
- Food Preparation & Service
- Hospitality & Tourism
- Human Resources
- IT Infrastructure, Operations & Support
- IT Systems & Solutions
- Industrial Engineering
- Installation & Maintenance
- Insurance
- Legal
- Logistic Support
- Management
- Marketing
- Mechanical Engineering
- Media & Communications
- Medical Information
- Medical Technician
- Nursing
- Personal Care & Home Health
- Pharmacy
- Physicians & Surgeons
- Production & Manufacturing
- Project Management
- Retail
- Sales
- Scientific Research & Development
- Security & Public Safety
- Social Science
- Software Development

### DE (42 sectors)
- Accounting
- Administrative Assistance
- Agriculture & Forestry
- Architecture
- Arts & Entertainment
- Banking & Finance
- Chemical Engineering
- Childcare
- Civil Engineering
- Cleaning & Sanitation
- Community & Social Service
- Construction
- Customer Service
- Data & Analytics
- Dental
- Education & Instruction
- Electrical Engineering
- Hospitality & Tourism
- Human Resources
- IT Infrastructure, Operations & Support
- IT Systems & Solutions
- Installation & Maintenance
- Insurance
- Legal
- Loading & Stocking
- Logistic Support
- Management
- Marketing
- Mechanical Engineering
- Media & Communications
- Medical Technician
- Nursing
- Pharmacy
- Production & Manufacturing
- Project Management
- Real Estate
- Retail
- Sales
- Scientific Research & Development
- Security & Public Safety
- Software Development
- Therapy
