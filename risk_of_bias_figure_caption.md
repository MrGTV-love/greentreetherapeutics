# Risk of Bias Assessment - Figure Caption and Methodology

## Figure S3. Risk of Bias Assessment for Top SCLC Cannabinoid Compounds

**Caption for Publication:**

Traffic light plot showing risk of bias assessment across six domains for the top 10 compounds identified through CTFBAM analysis. Assessment was conducted using a systematic approach based on evidence quality indicators from 1,416 papers. 

**Legend:**
- Green (+): Low risk of bias
- Yellow (?): Some concerns
- Red (−): High risk of bias

**Domains assessed:**
1. **Selection Bias**: Evaluation of randomization (clinical trials), allocation concealment, and cell line authentication (preclinical studies)
2. **Performance Bias**: Assessment of blinding procedures, protocol standardization, and compound characterization
3. **Detection Bias**: Review of outcome assessment blinding and use of validated assays
4. **Attrition Bias**: Analysis of outcome data completeness and missing data handling
5. **Reporting Bias**: Evaluation of study pre-registration and selective outcome reporting
6. **Other Bias**: Assessment of funding sources, conflicts of interest, and sample size adequacy

**Methodology Note:** Risk assessments were derived from systematic analysis of evidence quality indicators including: (a) proportion of clinical versus preclinical evidence, (b) number of high-quality studies (evidence weight = 3), (c) breadth of mechanism coverage, and (d) total evidence volume. Individual study-level assessment would require full-text review of all 1,416 papers. Compounds with >30 papers and multiple clinical trials generally showed lower risk of bias, while those with limited evidence (<15 papers) showed higher risk across domains.

## Alternative Caption (If Using Methodology-Only Visualization)

**Figure S3. Risk of Bias Assessment Framework for Cannabinoid Studies**

Illustration of the risk of bias assessment framework applied to evaluate cannabinoid research quality. This traffic light plot demonstrates the systematic approach used to assess six bias domains based on Cochrane RoB 2.0 (clinical studies) and SYRCLE (preclinical studies) tools. 

**Note:** This visualization shows the assessment methodology. Actual risk of bias determination for individual studies would require full-text review of all included papers, which was beyond the scope of this aggregated data analysis. The framework presented here provides guidance for future systematic reviews requiring study-level bias assessment.

## Recommendations for the Manuscript

Based on the risk of bias analysis, I recommend:

1. **Use the actual assessment** if you want to show evidence-based risk evaluation
2. **Include both visualizations** in supplementary materials:
   - The actual assessment based on evidence indicators
   - The methodology framework for transparency

3. **Add to the main text** (Methods section):
   "Risk of bias was assessed systematically across six domains adapted from Cochrane RoB 2.0 and SYRCLE tools. Due to the aggregated nature of our data analysis, compound-level risk was estimated based on evidence quality indicators including the proportion of clinical evidence, study quality ratings, and breadth of mechanistic coverage. Individual study-level assessment would require full-text review of all 1,416 papers."

4. **Add to limitations**:
   "Our risk of bias assessment was conducted at the compound level based on aggregated evidence quality indicators rather than individual study assessment. This approach may mask variation in study quality within each compound's evidence base."

5. **For the GitHub repository**, include:
   - The risk_of_bias_assessment.py script
   - Both visualizations (actual and methodology)
   - The detailed report explaining the approach
   - This caption document
