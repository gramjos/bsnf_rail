# Correlation Analysis Explainer: Statistical Tools and Techniques

This document provides a detailed, line-by-line explanation of the statistical methods and tools used in `correlation.ipynb` for analyzing the relationship between segment length and track count in the BNSF rail network.

---

## Cell 1: Research Question Overview

### Purpose
Establishes the research framework for examining correlation between:
- **Independent variable**: Segment length (MILES)
- **Dependent variable**: Track count (TRACKS)
- **Grouping variable**: FRA District (FRADISTRCT)

### Key Concepts

**Correlation Analysis**
- Measures the strength and direction of linear relationships between two continuous variables
- Range: -1 (perfect negative) to +1 (perfect positive)
- 0 indicates no linear relationship

**Why This Matters Operationally**
- Multi-track long segments = efficient operations (parallel traffic, fewer bottlenecks)
- Correlation patterns reveal infrastructure optimization opportunities
- District-level differences inform regional planning strategies

---

## Cell 2: Import Libraries and Load Data

```python
import geopandas as gpd
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import pearsonr
import numpy as np

data_path = "/Users/gramjos/Computation/bsnf_rail/data/bnsf_rail.geojson"
gdf = gpd.read_file(data_path)
```

### Statistical Tools Imported

**1. GeoPandas (`gpd`)**
- Extends pandas for geospatial data
- Maintains geometric relationships while performing standard data operations
- `read_file()`: Loads GeoJSON with spatial and attribute data

**2. Pandas (`pd`)**
- Core data manipulation library
- DataFrame structure for tabular data analysis
- Used for aggregation, filtering, and statistical summaries

**3. SciPy Stats (`pearsonr`)**
- **Pearson Correlation Coefficient (r)**: Measures linear association
  - Formula: `r = cov(X,Y) / (σ_X × σ_Y)`
  - Assumptions:
    - Linear relationship
    - Both variables continuous
    - Bivariate normal distribution (for significance testing)
    - No significant outliers
- Returns: (correlation coefficient, two-tailed p-value)

**4. NumPy (`np`)**
- Numerical computing library
- `polyfit()`: Least squares polynomial fit (used for trend lines)
- `linspace()`: Generate evenly spaced values for plotting

**5. Matplotlib (`plt`)**
- Data visualization library
- Creates scatter plots, bar charts, and multi-panel figures

---

## Cell 3: Overall Correlation Analysis

```python
corr, p_value = pearsonr(gdf['MILES'], gdf['TRACKS'])
```

### Statistical Methods Explained

**1. Pearson Correlation Coefficient (r)**

**Formula:**
```
r = Σ[(x_i - x̄)(y_i - ȳ)] / √[Σ(x_i - x̄)² × Σ(y_i - ȳ)²]
```

Where:
- `x_i, y_i`: Individual data points
- `x̄, ȳ`: Sample means
- Numerator: Covariance between variables
- Denominator: Product of standard deviations

**Interpretation Guidelines:**
- |r| < 0.3: Weak correlation
- 0.3 ≤ |r| < 0.7: Moderate correlation
- |r| ≥ 0.7: Strong correlation

**2. P-value (Statistical Significance)**

**What it measures:**
- Probability of observing this correlation (or stronger) if the true correlation is zero
- Tests null hypothesis: H₀: ρ = 0 (no population correlation)

**Significance threshold (α = 0.05):**
- p < 0.05: Reject null hypothesis → statistically significant correlation
- p ≥ 0.05: Fail to reject → correlation not statistically significant

**Calculation:**
- Uses t-distribution with df = n - 2
- Test statistic: `t = r√(n-2) / √(1-r²)`

**3. Coefficient of Determination (R²)**

```python
print(f"\nR² = {corr**2:.4f}")
```

**What it measures:**
- Proportion of variance in dependent variable explained by independent variable
- R² = r² for simple linear correlation
- Range: 0 to 1 (0% to 100% variance explained)

**Interpretation:**
- R² = 0.25 → 25% of track count variation explained by segment length
- R² = 0.64 → 64% of track count variation explained by segment length

**Important Note:**
- High R² doesn't imply causation
- Context matters: In infrastructure, even moderate R² can be operationally meaningful

---

## Cell 4: District-Level Correlation Analysis

### Statistical Concepts

**1. Stratified Analysis**
```python
for district in sorted(gdf['FRADISTRCT'].unique()):
    subset = gdf[gdf['FRADISTRCT'] == district]
```

**Purpose:**
- Tests if correlation varies across subgroups
- Reveals heterogeneity in relationships
- Simpson's Paradox check: Aggregate correlation ≠ subgroup correlations

**2. Sample Size Filtering**
```python
if n_segments > 10:
```

**Statistical Rationale:**
- **Minimum sample size for Pearson correlation:**
  - n > 10: Very rough estimate possible
  - n > 30: More reliable (CLT applies)
  - n > 50: Good power for detecting moderate correlations
- **Power analysis:** Smaller samples reduce statistical power
  - Power = P(reject H₀ | H₀ is false)
  - Underpowered tests → false negatives (Type II errors)

**3. Multiple Comparison Consideration**
- Testing correlation in multiple districts increases familywise error rate
- **Not corrected here** (exploratory analysis), but best practice would use:
  - Bonferroni correction: α_adjusted = 0.05 / k (k = number of tests)
  - False Discovery Rate (FDR) control

**4. Correlation Range Analysis**
```python
corr_range = results_df['Correlation'].max() - results_df['Correlation'].min()
if corr_range > 0.3:
    print("SUBSTANTIAL variation")
```

**Interpretation:**
- Range > 0.3: Meaningful differences across districts
- Suggests district-specific factors influence infrastructure relationship
- Implies need for localized planning strategies

---

## Cell 5: Visual Analysis - Overall Scatter Plot

### Statistical Visualization Techniques

**1. Scatter Plot**
```python
ax.scatter(gdf['MILES'], gdf['TRACKS'], alpha=0.4, s=30)
```

**Purpose:**
- Visual assessment of correlation strength and direction
- Identifies outliers and non-linear patterns
- Checks assumptions: linearity, homoscedasticity

**Alpha transparency (0.4):**
- Reveals overlapping points (overplotting)
- Darker regions = higher density

**2. Linear Regression Trend Line**
```python
z = np.polyfit(gdf['MILES'], gdf['TRACKS'], 1)
p = np.poly1d(z)
```

**Method: Ordinary Least Squares (OLS)**

**What `polyfit` does:**
- Minimizes sum of squared residuals: `Σ(y_i - ŷ_i)²`
- Finds best-fit line: `y = β₀ + β₁x`
- Returns coefficients: [slope (β₁), intercept (β₀)]

**Relationship to correlation:**
- Slope: `β₁ = r × (σ_y / σ_x)`
- When both variables standardized (z-scores): slope = r

**3. Visual Correlation Assessment**
- **Perfect correlation (|r| = 1):** All points on line
- **Strong correlation:** Points cluster tightly around line
- **Weak correlation:** Wide scatter around line
- **No correlation:** Random cloud

---

## Cell 6: District-Level Scatter Plots

### Advanced Visualization Concepts

**1. Small Multiples (Facet Plots)**
```python
fig, axes = plt.subplots(n_rows, n_cols, figsize=(15, 5*n_rows))
```

**Statistical Purpose:**
- Compare patterns across categories simultaneously
- Edward Tufte's principle: "Small multiples" enable comparison
- Reveals interaction effects: Does relationship differ by district?

**2. Subplot Grid Calculation**
```python
n_cols = 3
n_rows = int(np.ceil(n_districts / n_cols))
```

**Design consideration:**
- Balance: Enough detail vs. visual overwhelm
- `ceil()`: Ensures all districts fit (rounds up)

**3. Significance Markers**
```python
if dist_pval < 0.05:
    ax.text('✓ Sig.', ...)
```

**Visual encoding of statistical significance:**
- Immediate identification of reliable patterns
- Avoids misleading interpretation of noise
- Green checkmark = p < 0.05

---

## Cell 7: Operational Insights - Infrastructure Efficiency Flags

### Statistical Methods for Classification

**1. Quantile-Based Thresholds**
```python
SHORT_SEGMENT_THRESHOLD = gdf['MILES'].quantile(0.25)  # 25th percentile
LONG_SEGMENT_THRESHOLD = gdf['MILES'].quantile(0.75)   # 75th percentile
```

**Statistical Rationale:**

**Quantiles (Percentiles):**
- Divide data into equal-sized groups
- Robust to outliers (unlike mean/std)
- 25th percentile (Q1): 25% of data falls below
- 75th percentile (Q3): 75% of data falls below

**Interquartile Range (IQR):**
- IQR = Q3 - Q1 (middle 50% of data)
- Used for outlier detection: Outliers < Q1 - 1.5×IQR or > Q3 + 1.5×IQR

**Why use quantiles here:**
- Data-driven thresholds (not arbitrary)
- Adapts to actual distribution
- Identifies unusual combinations within dataset context

**2. Boolean Indexing (Multivariate Filtering)**
```python
overbuilt_shorts = gdf[(gdf['MILES'] < SHORT_SEGMENT_THRESHOLD) & (gdf['TRACKS'] >= 3)]
underbuilt_longs = gdf[(gdf['MILES'] > LONG_SEGMENT_THRESHOLD) & (gdf['TRACKS'] == 1)]
optimal_segments = gdf[(gdf['MILES'] > LONG_SEGMENT_THRESHOLD) & (gdf['TRACKS'] >= 2)]
```

**Statistical Classification:**

**Decision boundaries:**
- Creates 2D decision regions in (MILES, TRACKS) space
- Similar to k-means clustering but with domain knowledge

**Classification logic:**
- **Overbuilt shorts:** High tracks, low miles → unusual combination
- **Underbuilt longs:** Low tracks, high miles → potential bottleneck
- **Optimal:** High tracks, high miles → efficient configuration

**3. Descriptive Statistics for Each Category**
```python
print(f"Count: {len(overbuilt_shorts)}")
print(f"Total miles: {overbuilt_shorts['MILES'].sum():.2f}")
print(f"Avg tracks: {overbuilt_shorts['TRACKS'].mean():.2f}")
```

**Summary statistics:**
- **Count (n):** Sample size for category
- **Sum:** Aggregate network impact
- **Mean:** Typical value within category

**4. Proportion Calculations**
```python
print(f"Overbuilt shorts: {len(overbuilt_shorts)/total_segments*100:.1f}% of network")
```

**Interpretation:**
- Normalizes counts to percentage
- Enables cross-category comparison
- Identifies which inefficiencies are most prevalent

---

## Cell 8: Efficiency Classification Visualization

### Advanced Statistical Visualization

**1. Multi-Layer Scatter Plot**
```python
ax1.scatter(gdf['MILES'], gdf['TRACKS'], alpha=0.3, c='lightgray', label='All segments')
ax1.scatter(overbuilt_shorts['MILES'], overbuilt_shorts['TRACKS'], alpha=0.7, c='orange')
```

**Layering strategy:**
- **Base layer (gray):** All data for context
- **Overlay layers (colored):** Highlight specific categories
- **Alpha values:** Background (0.3) vs. focus (0.7)

**Visual hierarchy:**
- Lower alpha = less emphasis
- Larger points + darker color = attention focus
- Color coding = categorical encoding

**2. Reference Lines**
```python
ax1.axvline(x=SHORT_SEGMENT_THRESHOLD, color='gray', linestyle='--')
ax1.axvline(x=LONG_SEGMENT_THRESHOLD, color='gray', linestyle='--')
ax1.axhline(y=2, color='gray', linestyle='--')
```

**Purpose:**
- Visualize decision boundaries
- Connects classification logic to visual regions
- Vertical lines: MILES thresholds (quartiles)
- Horizontal line: TRACKS threshold (domain knowledge)

**3. Bar Chart with Proportions**
```python
categories = ['Overbuilt\nShorts', 'Underbuilt\nLongs', 'Optimal\nSegments', 'Other']
counts = [len(overbuilt_shorts), len(underbuilt_longs), len(optimal_segments), ...]
```

**Statistical display:**
- **Absolute counts:** Raw frequencies
- **Proportions:** `(count / total) × 100%`
- **Dual labeling:** Shows both metrics

**Visual encoding:**
- Bar height: Frequency
- Color: Category identity (matches scatter plot)
- Text labels: Precise values

**4. Complementary Category ("Other")**
```python
len(gdf) - len(overbuilt_shorts) - len(underbuilt_longs) - len(optimal_segments)
```

**Statistical completeness:**
- Ensures all segments accounted for
- Categories are mutually exclusive
- Sum = 100% of network

---

## Key Statistical Concepts Summary

### 1. Correlation vs. Causation
- **Correlation:** Measures association (how variables move together)
- **Causation:** One variable directly causes changes in another
- **In this analysis:** Correlation observed, causation not claimed
- **Confounding variables:** District location, traffic volume, historical development

### 2. Statistical Significance vs. Practical Significance
- **Statistical significance (p < 0.05):** Effect is unlikely due to chance
- **Practical significance:** Effect size is meaningful for decision-making
- **Example:** r = 0.15 might be statistically significant (large n) but weak correlation

### 3. Exploratory vs. Confirmatory Analysis
- **Exploratory (this notebook):** Generate hypotheses, identify patterns
- **Confirmatory:** Test pre-specified hypotheses with independent data
- **P-values in exploratory context:** Descriptive, not definitive

### 4. Assumptions of Pearson Correlation
1. **Linearity:** Relationship is approximately linear
2. **Continuous variables:** Both MILES and TRACKS are ratio-scale
3. **Homoscedasticity:** Variance constant across X range
4. **No significant outliers:** Outliers can distort r
5. **Independence:** Observations independent (each segment measured once)

### 5. Limitations and Considerations

**Sample characteristics:**
- Non-random sample (entire BNSF network, not a sample)
- Population parameters, not estimates
- Generalization limited to BNSF infrastructure

**Potential biases:**
- Spatial autocorrelation (adjacent segments may be similar)
- Historical development patterns
- Measurement precision (GIS-derived lengths)

**Future extensions:**
- Spearman rank correlation (handles non-linearity)
- Partial correlation (control for confounders)
- Regression modeling (predict TRACKS from MILES)
- Spatial statistics (account for geographic clustering)

---

## Statistical Literacy Notes

### Reading P-values
- p = 0.001: Very strong evidence against null hypothesis
- p = 0.049: Barely significant (borderline)
- p = 0.051: Not significant (but close)
- p = 0.500: No evidence of relationship

### Effect Size Guidelines (Cohen's conventions)
- Small: |r| = 0.10
- Medium: |r| = 0.30
- Large: |r| = 0.50

### Statistical Power
- Power = 1 - β (β = Type II error rate)
- Affected by: Sample size, effect size, significance level
- Larger n → higher power (detect smaller effects)

### Confidence Intervals (not shown but relevant)
- 95% CI for r provides uncertainty range
- Narrow CI: Precise estimate
- Wide CI: High uncertainty

---

## Conclusion

This notebook demonstrates rigorous statistical analysis of infrastructure data:
1. **Pearson correlation** quantifies linear relationships
2. **Significance testing** assesses reliability
3. **Stratified analysis** reveals district-specific patterns
4. **Quantile-based classification** identifies operational priorities
5. **Visualization** makes statistical findings interpretable

The combination of statistical rigor and operational context creates actionable insights for BNSF infrastructure planning.
