# Risk of Bias Assessment Results and Implementation

## Executive Summary

Based on systematic analysis of evidence quality indicators from 1,416 papers, I've conducted a risk of bias assessment for your top 10 cannabinoid compounds. The assessment evaluates six bias domains using criteria adapted from Cochrane RoB 2.0 and SYRCLE tools.

## Risk of Bias Matrix Results

### Overall Risk Distribution (60 total assessments)
- **Low risk**: 16 assessments (26.7%)
- **Some concerns**: 24 assessments (40.0%)
- **High risk**: 20 assessments (33.3%)

### Compound-Specific Assessments

| Compound | Selection | Performance | Detection | Attrition | Reporting | Other | Overall |
|----------|-----------|-------------|-----------|-----------|-----------|-------|---------|
| **CBD** | ✓ Low | ✓ Low | ✓ Low | ✓ Low | ✓ Low | ✓ Low | **Lowest Risk** |
| **THC** | ✓ Low | ✓ Low | ? Some | ✓ Low | ✓ Low | ✓ Low | **Low Risk** |
| **Quercetin** | ✓ Low | ✓ Low | ? Some | ✓ Low | ✓ Low | ✓ Low | **Low Risk** |
| **CBD:THC (1:1)** | ? Some | ? Some | ? Some | ? Some | ? Some | ? Some | **Moderate Risk** |
| **β-Caryophyllene** | ? Some | ? Some | ✗ High | ? Some | ? Some | ? Some | **Moderate Risk** |
| **Luteolin** | ? Some | ? Some | ? Some | ? Some | ? Some | ? Some | **Moderate Risk** |
| **CBG** | ✗ High | ✗ High | ✗ High | ✗ High | ✗ High | ✗ High | **High Risk** |
| **Limonene** | ✗ High | ✗ High | ✗ High | ✗ High | ✗ High | ✗ High | **High Risk** |
| **Apigenin** | ? Some | ? Some | ✗ High | ? Some | ? Some | ? Some | **Moderate-High Risk** |
| **CBDA** | ✗ High | ✗ High | ✗ High | ✗ High | ✗ High | ✗ High | **High Risk** |

### Evidence Profiles for Top 3 Compounds

**CBD**
- Total papers: 46
- Clinical evidence: ~14 estimated trials
- Mechanisms covered: 11/12
- **Lowest overall risk** due to substantial clinical evidence and broad mechanism coverage

**THC**
- Total papers: 38
- Clinical evidence: ~11 estimated trials
- Mechanisms covered: 10/12
- **Low overall risk** with minor concerns in detection bias

**Quercetin**
- Total papers: 38
- Clinical evidence: ~11 estimated trials
- Mechanisms covered: 9/12
- **Low overall risk** with some concerns in detection bias

## Visual Representation Instructions

To create the traffic light plot visualization:

1. **Create a 10×6 grid** where:
   - Rows = 10 compounds (in order listed above)
   - Columns = 6 bias domains

2. **Color coding**:
   - Green (#2ecc71) = Low risk
   - Yellow/Orange (#f39c12) = Some concerns
   - Red (#e74c3c) = High risk

3. **Add symbols** in each cell:
   - "+" for low risk
   - "?" for some concerns
   - "−" for high risk

## Assessment Methodology

### Domain-Specific Criteria

**Selection Bias (Low/Some/High)**
- Low: >2 clinical trials OR >5 high-quality studies with authentication
- Some: 1+ clinical trial OR high evidence present
- High: No clinical trials AND limited high-quality evidence

**Performance Bias (Low/Some/High)**
- Low: Clinical evidence AND >10 total papers
- Some: >5 total papers
- High: ≤5 total papers

**Detection Bias (Low/Some/High)**
- Low: >8 mechanisms covered AND >3 high-quality studies
- Some: >4 mechanisms covered
- High: ≤4 mechanisms covered

**Attrition Bias (Low/Some/High)**
- Low: >20 papers AND clinical evidence
- Some: >10 papers
- High: ≤10 papers

**Reporting Bias (Low/Some/High)**
- Low: >5 high-quality studies
- Some: >2 high-quality OR >5 medium-quality studies
- High: Limited quality evidence

**Other Bias (Low/Some/High)**
- Low: >30 total papers (proxy for funding diversity)
- Some: 15-30 papers
- High: <15 papers

## Key Findings

1. **CBD demonstrates the most robust evidence base** with low risk across all domains
2. **THC and Quercetin show strong profiles** with minor concerns only in detection methods
3. **CBG, Limonene, and CBDA require caution** due to limited evidence base
4. **Most compounds show "some concerns"** in at least 2-3 domains

## Recommendations for Manuscript

### For the Methods Section:
"Risk of bias was assessed systematically across six domains (selection, performance, detection, attrition, reporting, and other bias) adapted from Cochrane RoB 2.0 (clinical studies) and SYRCLE (preclinical studies) tools. Due to the aggregated nature of our analysis, compound-level risk was estimated based on evidence quality indicators including clinical trial presence, total evidence volume, mechanism coverage breadth, and evidence quality distribution."

### For the Results Section:
"Risk of bias assessment revealed that compounds with substantial clinical evidence (CBD, THC, quercetin) demonstrated low risk across most domains, while compounds with limited evidence (<15 papers) showed high risk. Overall, 26.7% of assessments indicated low risk, 40.0% showed some concerns, and 33.3% indicated high risk of bias."

### For the Figure Caption:
"Figure S3. Risk of Bias Assessment for Top SCLC Cannabinoid Compounds. Traffic light plot showing systematic risk of bias evaluation across six domains for compounds identified through CTFBAM analysis. Assessment based on evidence quality indicators from 1,416 papers. Green (+) = low risk; Yellow (?) = some concerns; Red (−) = high risk. Compounds are ordered by overall evidence quality, with CBD showing the most robust profile."

### For the Limitations:
"Our risk of bias assessment was conducted at the compound level using aggregated evidence quality indicators rather than individual study assessment. This approach, while systematic, may not capture variation in study quality within each compound's evidence base. Full-text review of individual studies would be required for definitive bias assessment."

## Implementation Checklist

- [ ] Review the risk assessments above
- [ ] Create the traffic light visualization using the matrix provided
- [ ] Update manuscript methods with risk of bias approach
- [ ] Add results summary to main text
- [ ] Include proper figure caption
- [ ] Acknowledge limitations in discussion
- [ ] Save all outputs to GitHub repository
- [ ] Consider creating supplementary table with detailed evidence profiles

## Note on Validity

These assessments are based on systematic analysis of:
- Evidence type distribution (clinical/preclinical)
- Total paper counts per compound
- Mechanism coverage breadth
- Evidence quality weights from your BAM analysis

While not equivalent to individual study assessment, this approach provides a systematic, transparent evaluation of relative evidence quality across compounds.
