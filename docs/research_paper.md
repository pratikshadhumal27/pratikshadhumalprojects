# Customer Segmentation and Churn Pattern Analytics in European Banking

**Author:** Pratiksha Shivnath Dhumal

## Abstract
This study analyses 10,000 retail banking customers in France, Germany and Spain to find where churn is concentrated. The overall churn rate is 20.37%. Churn is much higher among customers aged 46-60 (51.12%), customers in Germany (32.44%), inactive members (26.85%) and customers holding three or four products. Credit score band, tenure group and credit card ownership show no statistically significant relationship with churn at the 5% level.

## 1. Introduction
Losing customers reduces lifetime value, raises acquisition costs and makes revenue less stable. A single bank-wide churn rate does not show which customers are leaving. This study splits churn by geography, demographics, engagement and financial profile.

## 2. Objectives
1. Measure the overall churn rate.
2. Describe how churn is distributed across customer segments.
3. Compare churn between the three countries.
4. Examine churn among high-value customers.
5. Evaluate engagement and tenure patterns.

## 3. Data and method
The dataset has 10,000 rows and 14 columns, all recorded for 2025. Validation found no missing values and no duplicate customer IDs. Binary fields contain only 0 and 1. Some surnames contain "?" characters, which suggests an encoding fault; the column was removed because it identifies people and is not used. The year column was removed because it is constant.

| Segment | Definition |
|---|---|
| Age | <30, 30-45, 46-60, 60+ |
| Credit score | Low below 580, Medium 580-719, High 720 and above |
| Tenure (years) | New 0-2, Mid-term 3-6, Long-term 7-10 |
| Balance | Zero 0, Low above 0 and below 100,000, High 100,000 and above |
| High-value customer | Balance of 100,000 or more |

Churn rate is the share of customers with Exited = 1. The risk index is a segment's churn rate divided by the overall rate. The engagement drop indicator is the inactive churn rate divided by the active churn rate. Chi-square tests of independence were used to check whether each segment is related to churn.

## 4. Results

### 4.1 Overall
2,037 of 10,000 customers exited, a churn rate of 20.37%.

### 4.2 Geography
| Country | Customers | Churned | Churn rate | Risk index |
|---|---|---|---|---|
| France | 5,014 | 810 | 16.15% | 0.79 |
| Germany | 2,509 | 814 | 32.44% | 1.59 |
| Spain | 2,477 | 413 | 16.67% | 0.82 |

Germany has a quarter of customers but 39.96% of churners.

![Churn by country](../reports/figures/churn_by_Geography.png)

### 4.3 Age and gender
| Age group | Customers | Churn rate | Share of churners |
|---|---|---|---|
| <30 | 1,641 | 7.56% | 6.09% |
| 30-45 | 6,248 | 15.30% | 46.93% |
| 46-60 | 1,647 | 51.12% | 41.34% |
| 60+ | 464 | 24.78% | 5.65% |

Female customers churn at 25.07% and male customers at 16.46%.

### 4.4 Geography and age
Germany's 46-60 group has the highest rate: 67.33% (338 of 502 customers).

![Geography and age](../reports/figures/geography_age_heatmap.png)

### 4.5 Engagement, products and tenure
Inactive members churn at 26.85% and active members at 14.27%, a ratio of 1.88. Among customers aged 46-60 the gap is 68.36% against 35.35%.

| Products | Customers | Churn rate |
|---|---|---|
| 1 | 5,084 | 27.71% |
| 2 | 4,590 | 7.58% |
| 3 | 266 | 82.71% |
| 4 | 60 | 100.00% |

Tenure groups are close to one another (19.51% to 21.15%).

### 4.6 Financial profile
| Average | Retained | Churned |
|---|---|---|
| Credit score | 651.85 | 645.35 |
| Age | 37.41 | 44.84 |
| Tenure | 5.03 | 4.93 |
| Balance | 72,745 | 91,109 |
| Products | 1.54 | 1.48 |
| Estimated salary | 99,738 | 101,466 |

Average salary is similar for both groups. Balance differs much more.

### 4.7 High-value customers
Of 4,799 high-balance customers, 1,211 exited (25.23%). Their balances total about 159.5 million, which is most of the 185.6 million held by all churned customers. Churned customers held 24.26% of all balances. Within the high-balance group, churn is 35.91% in Germany, 17.98% in France and 17.51% in Spain.

### 4.8 Statistical tests
| Segment | p-value | Related to churn at 5%? |
|---|---|---|
| Number of products | below 0.001 | Yes |
| Age group | below 0.001 | Yes |
| Geography | below 0.001 | Yes |
| Activity | below 0.001 | Yes |
| Balance segment | below 0.001 | Yes |
| Gender | below 0.001 | Yes |
| Credit score band | 0.060 | No |
| Tenure group | 0.253 | No |
| Credit card | 0.492 | No |

## 5. Recommendations
These are proposals to test, not proven remedies.

1. **Customers aged 46-60.** Offer relationship reviews and products suited to this life stage. The group is 16.47% of customers and 41.34% of churners.
2. **Germany.** Investigate causes through exit surveys, pricing comparison and complaint data before designing a campaign.
3. **Inactive members.** Run re-engagement outreach and compare against a control group.
4. **Three or four products.** Review how these products were sold and whether they fit the customer.
5. **One-product customers.** Test an offer of a second, relevant product.
6. **High-balance customers.** Add early-warning monitoring and a named contact, starting in Germany.

## 6. Limitations
- The data is a single snapshot, so it cannot show how churn changes over time.
- The associations are not proof of cause.
- The dataset does not state a currency or give revenue per customer. Balance lost is a measure of deposits at risk, not lost revenue.
- No German customer has a zero balance, unlike about 48% in France and Spain. This should be checked with the data owner.
- The groups with three or four products are small (326 customers).
- Cut-off values for bands are analyst choices.

## 7. Conclusion
Churn is concentrated in identifiable segments: middle-aged to older customers, Germany, inactive members and unusual product holdings. Retention effort aimed at these segments is likely to be more useful than a general campaign, provided each action is tested.
