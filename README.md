# EconoCausal – Dynamic Pricing via Double Machine Learning

### Applying Causal Machine Learning to Understand Price Sensitivity and Optimize Discount Strategies

## Project Overview

EconoCausal is a data-driven pricing analytics project that applies **Double Machine Learning (DML)** to estimate the causal impact of price changes and discounts on customer purchasing behavior.

Unlike traditional predictive models that identify patterns and correlations, this project focuses on understanding the causal effects of pricing interventions. It estimates how changes in price influence purchasing quantity and uses these insights to develop targeted, budget-constrained discount strategies.

The project combines causal inference, machine learning, economic reasoning, and interactive data visualization to support informed pricing decisions in e-commerce.

## Problem Statement

Dynamic pricing is an important strategy in modern e-commerce. However, understanding whether a price change actually influences customer purchasing behavior is challenging because purchasing decisions are affected by multiple factors.

Traditional analytical approaches may identify relationships between price and quantity but cannot necessarily distinguish causal effects from correlations.

EconoCausal addresses this challenge by using Double Machine Learning to estimate the impact of pricing interventions while accounting for relevant customer and transaction characteristics.

## Project Objectives

- Estimate the causal impact of price changes on purchasing quantity.
- Identify customer-product segments with different price sensitivities.
- Apply Double Machine Learning to reduce confounding bias.
- Estimate Average Treatment Effects (ATE) and Conditional Average Treatment Effects (CATE).
- Perform causal validation and robustness analysis.
- Develop budget-constrained discount targeting strategies.
- Present actionable insights through an interactive Streamlit dashboard.

## Dataset

**Dataset:** Online Retail II

**Source:** UCI Machine Learning Repository

The dataset contains historical online retail transactions, including product, customer, quantity, price, and transaction information.

The transaction data was processed to construct customer-product histories and derive features for causal analysis.

## Methodology

The project follows an end-to-end causal machine learning workflow.

1. **Data Collection and Preprocessing**

   - Load and clean the Online Retail II dataset.
   - Handle missing values and inconsistent records.
   - Prepare transaction-level data for causal analysis.

2. **Feature Engineering**

   - Construct customer-product histories.
   - Generate previous price and previous quantity features.
   - Calculate transaction intervals.

3. **Causal Framework Definition**

   - Treatment (T): Price changes, including price increases and decreases and discount strategies, includind moderate and high discounts against no discount.
   - Outcome (Y): Change in purchasing quantity.
   - Covariates (X): Previous price, previous quantity, and days since previous purchase.

4. **Double Machine Learning**

   Implemented Linear Double Machine Learning (LinearDML) using:

   - Logistic Regression for the treatment model.
   - Random Forest Regression for the outcome model.
   - EconML for causal effect estimation.

5. **Causal Effect Estimation**

   - Average Treatment Effect (ATE).
   - Conditional Average Treatment Effect (CATE).
   - Individual-level treatment effect analysis where applicable.

6. **Causal Validation**

   - Causal validation checks.
   - Robustness analysis.
   - Sensitivity analysis.

7. **Prescriptive Pricing Strategy**

   Develop a budget-constrained discount targeting approach using estimated heterogeneous treatment effects to support more informed discount allocation.

## Technology Stack

| Category                | Technologies                           |
| ----------------------- | -------------------------------------- |
| Programming             | Python                                 |
| Data Processing         | Pandas, NumPy                          |
| Machine Learning        | Scikit-learn                           |
| Causal Machine Learning | EconML, DoWhy                          |
| Statistical Analysis    | Statistical Analysis, Causal Inference |
| Data Visualization      | Matplotlib, Seaborn                    |
| Dashboard               | Streamlit                              |
| Dataset                 | UCI Online Retail II                   |

## Interactive Streamlit Dashboard

An interactive dashboard was developed to explore causal insights and support pricing strategy analysis.

**Key dashboard capabilities:**

- Explore customer-product pricing insights.
- Analyze estimated causal treatment effects.
- Examine discount targeting recommendations.
- Evaluate candidate selection under budget constraints.
- Visualize causal insights and business strategies.

## Key Outcomes

- Developed an end-to-end causal machine learning pipeline.
- Estimated heterogeneous treatment effects using Double Machine Learning.
- Analyzed variations in customer responses to pricing interventions.
- Performed causal validation, robustness checks, and sensitivity analysis.
- Developed a budget-constrained discount targeting strategy.
- Built a six-page interactive Streamlit dashboard for exploring pricing insights and recommendations.

## Business Impact

EconoCausal demonstrates how causal machine learning can support data-driven pricing decisions.

Instead of applying uniform discounts to all customers, businesses can use estimated treatment effects to identify potentially responsive customer-product segments and allocate discount budgets more strategically.

The recommended strategy emphasizes evaluating profitability and margins rather than relying solely on purchasing quantity.

## Project Structure

The project includes data preprocessing, feature engineering, causal modeling, validation, pricing strategy analysis, and dashboard development.

Refer to the repository folders and source files for the implementation details.

## Future Enhancements

- Integrate real-time transaction data.
- Explore additional causal inference algorithms.
- Improve customer-level price sensitivity estimation.
- Incorporate profit and margin optimization into discount allocation.
- Evaluate pricing strategies through controlled experiments.

---

*EconoCausal – Turning pricing data into causal insights and smarter business decisions.*
