
# SQL Analysis – TellCo Telecom Analytics

## 1. Introduction
SQL Server was used to store, validate, join and analyse telecom customer data.

## 2. Database Information
- Database: TellCo_Analytics
- Platform: Microsoft SQL Server
- Interface: SQL Server Management Studio (SSMS)

## 3. Tables Imported

| Table Name | Records |
|---|---:|
| User_Engagement | 106856 |
| User_Experience | 106856 |
| Customer_Satisfaction | 106856 |
| Application_Usage | 7 |
| Handset_Analysis | 10 |
| Manufacturer_Analysis | 3 |

## 4. SQL Analysis Performed

1. Overall customer engagement analysis
2. Session frequency analysis
3. Top customer data usage analysis
4. Traffic category analysis
5. Engagement by handset type
6. Customer experience analysis
7. Customer satisfaction analysis
8. Satisfaction cluster analysis
9. Application usage analysis
10. Top handset analysis
11. Manufacturer analysis
12. Experience versus satisfaction analysis
13. Engagement versus satisfaction analysis
14. CTE-based engagement analysis
15. Window function and ranking analysis
16. Overall business performance summary

## 5. SQL Concepts Used

- SELECT and WHERE
- GROUP BY and ORDER BY
- Aggregate functions
- CASE statements
- INNER JOIN
- Common Table Expressions (CTEs)
- Subqueries
- Window functions
- DENSE_RANK()
- ROUND() and CAST()

## 6. Data Validation

All six imported tables were checked against their expected record counts.

The three customer-level tables contain 106856 records each.

Customer_ID was maintained as a text field to preserve customer identifiers.

## 7. Business Objectives

- Understand customer engagement.
- Analyse network experience.
- Evaluate customer satisfaction.
- Identify application usage patterns.
- Compare handset and manufacturer popularity.
- Support data-driven business decisions.

## 8. Conclusion

SQL analysis integrated the telecom datasets and provided a structured approach to examining customer engagement, network experience and satisfaction.

The SQL work complements the Python analysis and Streamlit dashboard.

## Author
Aditya Tambe
