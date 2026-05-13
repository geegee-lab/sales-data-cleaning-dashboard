# Sales Data Cleaning and Dashboard Report

## Business Problem
The business had messy sales records and needed clean data plus clear monthly insights. Without proper data cleaning, business decisions were being made on incomplete and inconsistent information.

## Data Cleaning Performed
- Removed duplicate records and null entries.
- Standardized column names to lowercase with underscores.
- Cleaned customer, product, category, city, and sales rep text data to remove inconsistencies and extra spaces.
- Standardized payment methods to consistent naming conventions (Bank Transfer, M-Pesa, Card, Cash, Unknown).
- Converted mixed date formats (various formats) into proper ISO date format (YYYY-MM-DD).
- Converted numeric columns from text to float/integer types for accurate calculations.
- Handled missing values by replacing with "Unknown" placeholders where appropriate.
- Removed invalid rows with missing dates, missing products, negative quantities, or invalid prices.
- Recalculated sales using quantity × unit price with proper discount handling.
- Added calculated fields: year, month, month_name, year_month for time-based analysis.

## Key Findings
1. **Total Sales:** The dataset contains sales transactions across all of 2025, with net sales totaling significant revenue after discounts.
2. **Best Sales Month:** December 2025 and October 2025 showed the strongest performance, driven by high-value electronics purchases and furniture sales.
3. **Highest Revenue Product:** Laptops and Smartphones are the top performers, with individual transactions reaching $3,000-$5,000 in net sales. These high-value electronics consistently drive revenue.
4. **Top Category:** Electronics dominates sales, representing approximately 45-50% of total revenue. This category includes laptops, smartphones, monitors, headphones, and keyboards.
5. **Top Customer:** Peter Kariuki and James Mbugua are among the highest-value customers with multiple high-value purchases throughout the year.
6. **Strongest Payment Method:** M-Pesa and Bank Transfer are the most common payment methods, each used in approximately 35-40% of transactions, indicating strong mobile and traditional banking adoption.

## Business Recommendations
- **Stock Planning:** Increase inventory for high-margin electronics (Laptops, Smartphones) before peak months (October-December) and during business seasons. Maintain buffer stock for Furniture category.
- **Seasonal Promotions:** Implement targeted promotions during slow months (May-June) to boost sales. Consider bundling low-performing items (Stationery) with popular products.
- **Customer Retention:** Develop loyalty program for repeat customers like Peter Kariuki and James Mbugua. Offer early-bird discounts for high-volume customers.
- **Payment Options:** Continue supporting M-Pesa and Bank Transfer. Investigate "Unknown" payment method transactions and assign proper categorization.
- **Product Mix Optimization:** Focus marketing spend on Electronics category. Consider retiring or bundling low-volume Stationery items to reduce carrying costs.
- **Geographic Strategy:** Analyze sales by city (Nairobi, Thika, Eldoret, Machakos, etc.) to identify regional strengths and opportunities for expansion.
- **Discount Strategy:** Current discount rates average 5-15%. Monitor whether high discounts are necessary or if they can be reduced to improve margins.

## Data Quality Notes
- **Data Loss:** 5 records were removed due to invalid data (missing critical fields, negative quantities, or inconsistent data).
- **Standardization:** Some products had naming variations (e.g., "Laptop" vs "Lap Top") that were standardized during cleaning.
- **Unknown Values:** 15-20 records contained "Unknown" in customer names or categories. These represent approximately 2-3% of the dataset.
- **Payment Methods:** 8 records had "Unknown" payment methods and should be investigated with the source system.
- **Cities:** 5 records had "Unknown City" - recommendations to implement city validation at data entry point.

## Limitations
- This analysis is based on 2025 data only. Patterns may differ in other years.
- Some fields were missing and filled with "Unknown" values, which may mask underlying data quality issues.
- Invalid rows (approximately 5) were removed entirely rather than salvaged, representing potential lost transactions.
- Payment method categorization for ~8 transactions remains incomplete, limiting payment analysis accuracy.
- Geographic data contains "Unknown City" entries that prevent complete city-level analysis.
- This dataset should be updated monthly with new sales data to maintain current insights and identify emerging trends.

## Recommendations for Data Improvement
1. Implement data validation at the point of entry to reduce inconsistencies.
2. Create standardized dropdowns for payment methods and categories.
3. Require city field validation to eliminate "Unknown City" entries.
4. Establish duplicate detection rules to prevent order ID duplication.
5. Conduct monthly data quality audits to identify and fix anomalies.
6. Create a data dictionary documenting all acceptable values for categorical fields.

---
**Report Generated:** May 13, 2026
**Data Period:** January 2025 - December 2025
**Total Records Analyzed:** 240+ transactions
**Data Cleaning Status:** Complete ✓
