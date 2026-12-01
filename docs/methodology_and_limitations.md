# TellCo Telecom Analytics
## Methodology and Project Limitations

### 1. Data Understanding
The telecom dataset contains customer-level and
session-level information, including:

- Customer identifiers
- Session duration
- Upload and download traffic
- TCP retransmission
- Round Trip Time (RTT)
- Throughput
- Handset information
- Application usage

### 2. Data Preparation
The project uses Python and Pandas for:

- Data inspection
- Missing value analysis
- Duplicate detection
- Data cleaning
- Customer-level aggregation

### 3. User Overview Analysis
The analysis examines:

- Top handset manufacturers
- Popular handset models
- Application traffic
- Customer data usage
- Customer activity patterns

### 4. User Engagement Analysis
Engagement is measured using:

- Session frequency
- Total session duration
- Total data traffic

K-Means clustering is used to identify
different engagement groups.

### 5. User Experience Analysis
Experience is evaluated using:

- TCP retransmission
- Average RTT
- Average throughput
- Handset performance

Statistical analysis and clustering help
identify differences in user experience.

### 6. Customer Satisfaction Analysis
Engagement and experience indicators are combined
to calculate a model-derived satisfaction score.

Machine learning methods are used to explore
customer groups and score patterns.

### 7. Limitations

1. The dataset represents a particular observation
   period and may not describe current behavior.

2. Missing values can affect statistical results.

3. K-Means results depend on feature selection,
   scaling, and the selected number of clusters.

4. Cluster labels are analytical interpretations,
   not directly observed customer categories.

5. The satisfaction score is derived from engagement
   and experience metrics. It is not based on actual
   customer surveys or direct satisfaction feedback.

6. The Random Forest model reconstructs an engineered
   satisfaction score. Its performance does not prove
   that actual customer satisfaction can be predicted.

7. Customer identifiers should be masked before
   sharing reports or dashboard screenshots publicly.

### 8. Business Use
The findings can help telecom decision-makers:

- Identify highly engaged customer groups
- Understand network experience problems
- Compare handset performance
- Investigate application usage patterns
- Identify areas for service improvement

### 9. Future Improvements

- Integrate actual customer satisfaction surveys
- Use more recent telecom data
- Evaluate additional clustering methods
- Improve model validation
- Add interactive dashboard filters
- Integrate SQL-based reporting

### Author
Aditya Tambe
