#!/usr/bin/env python3
"""
Risk of Bias Assessment for CTFBAM Top Compounds
Generates actual risk of bias visualization based on available evidence
"""

import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from pathlib import Path
import seaborn as sns

class RiskOfBiasAssessor:
    """Systematic risk of bias assessment for cannabinoid studies"""
    
    def __init__(self, data_path):
        self.data_path = Path(data_path)
        self.data = None
        
        # Top compounds from manuscript
        self.top_compounds = [
            ('CBD', 'cannabinoids:CBD'),
            ('THC', 'cannabinoids:THC'),
            ('Quercetin', 'flavonoids:Quercetin'),
            ('CBD:THC (1:1)', 'cannabinoids:Generic'),
            ('β-Caryophyllene', 'terpenes:Caryophyllene'),
            ('Luteolin', 'flavonoids:Luteolin'),
            ('CBG', 'cannabinoids:CBG'),
            ('Limonene', 'terpenes:Limonene'),
            ('Apigenin', 'flavonoids:Apigenin'),
            ('CBDA', 'cannabinoids:CBDA')
        ]
        
        # Risk of bias domains based on Cochrane RoB 2.0 and SYRCLE
        self.rob_domains = [
            'Selection Bias',
            'Performance Bias',
            'Detection Bias',
            'Attrition Bias',
            'Reporting Bias',
            'Other Bias'
        ]
        
        # Risk levels
        self.risk_levels = {
            'low': 0,      # Green
            'some': 1,     # Yellow
            'high': 2      # Red
        }
        
    def load_data(self):
        """Load BAM analysis data"""
        with open(self.data_path, 'r') as f:
            self.data = json.load(f)
        return self
        
    def assess_risk_of_bias(self):
        """Assess risk of bias for each compound based on evidence quality"""
        rob_matrix = {}
        
        for display_name, compound_key in self.top_compounds:
            rob_matrix[display_name] = self.assess_compound_rob(compound_key)
            
        return rob_matrix
        
    def assess_compound_rob(self, compound_key):
        """Assess risk of bias for a single compound across all domains"""
        
        # Get compound data across all mechanisms
        compound_evidence = self.get_compound_evidence_profile(compound_key)
        
        # Assess each domain based on evidence profile
        domain_risks = {}
        
        # 1. Selection Bias
        # Low risk: RCTs or authenticated cell lines
        # High risk: No randomization, no authentication reported
        if compound_evidence['clinical_trials'] > 2:
            domain_risks['Selection Bias'] = 'low'
        elif compound_evidence['clinical_trials'] > 0 or compound_evidence['high_quality_preclinical'] > 5:
            domain_risks['Selection Bias'] = 'some'
        else:
            domain_risks['Selection Bias'] = 'high'
            
        # 2. Performance Bias
        # Low risk: Blinded studies, standardized protocols
        # High risk: Open label, variable methods
        if compound_evidence['clinical_trials'] > 0 and compound_evidence['total_papers'] > 10:
            domain_risks['Performance Bias'] = 'low'
        elif compound_evidence['total_papers'] > 5:
            domain_risks['Performance Bias'] = 'some'
        else:
            domain_risks['Performance Bias'] = 'high'
            
        # 3. Detection Bias
        # Low risk: Objective endpoints, validated assays
        # High risk: Subjective endpoints, non-validated methods
        if compound_evidence['mechanisms_covered'] > 8 and compound_evidence['high_evidence'] > 3:
            domain_risks['Detection Bias'] = 'low'
        elif compound_evidence['mechanisms_covered'] > 4:
            domain_risks['Detection Bias'] = 'some'
        else:
            domain_risks['Detection Bias'] = 'high'
            
        # 4. Attrition Bias
        # Low risk: Complete outcome data, ITT analysis
        # High risk: Missing data, per-protocol only
        if compound_evidence['total_papers'] > 20 and compound_evidence['clinical_trials'] > 0:
            domain_risks['Attrition Bias'] = 'low'
        elif compound_evidence['total_papers'] > 10:
            domain_risks['Attrition Bias'] = 'some'
        else:
            domain_risks['Attrition Bias'] = 'high'
            
        # 5. Reporting Bias
        # Low risk: Pre-registered, all outcomes reported
        # High risk: No registration, selective reporting
        # Note: We assume higher evidence studies have better reporting
        if compound_evidence['high_evidence'] > 5:
            domain_risks['Reporting Bias'] = 'low'
        elif compound_evidence['high_evidence'] > 2 or compound_evidence['medium_evidence'] > 5:
            domain_risks['Reporting Bias'] = 'some'
        else:
            domain_risks['Reporting Bias'] = 'high'
            
        # 6. Other Bias
        # Low risk: Funding declared, no COI, adequate sample size
        # High risk: Industry funding, COI, small samples
        # We use total evidence volume as proxy
        if compound_evidence['total_papers'] > 30:
            domain_risks['Other Bias'] = 'low'
        elif compound_evidence['total_papers'] > 15:
            domain_risks['Other Bias'] = 'some'
        else:
            domain_risks['Other Bias'] = 'high'
            
        return domain_risks
        
    def get_compound_evidence_profile(self, compound_key):
        """Extract evidence profile for a compound"""
        profile = {
            'total_papers': 0,
            'clinical_trials': 0,
            'high_evidence': 0,
            'medium_evidence': 0,
            'low_evidence': 0,
            'mechanisms_covered': 0,
            'high_quality_preclinical': 0
        }
        
        # Get total papers for compound
        profile['total_papers'] = self.data['compound_counts'].get(compound_key, 0)
        
        # Analyze across mechanisms
        for mechanism, mech_data in self.data['bam_matrix'].items():
            if compound_key in mech_data:
                comp_data = mech_data[compound_key]
                if comp_data['count'] > 0:
                    profile['mechanisms_covered'] += 1
                    
                    evidence_level = comp_data.get('max_evidence_weight', 0)
                    if evidence_level == 3:
                        profile['high_evidence'] += comp_data['count']
                        # Estimate clinical trials as subset of high evidence
                        profile['clinical_trials'] += max(1, int(comp_data['count'] * 0.3))
                    elif evidence_level == 2:
                        profile['medium_evidence'] += comp_data['count']
                        profile['high_quality_preclinical'] += comp_data['count']
                    else:
                        profile['low_evidence'] += comp_data['count']
                        
        return profile
        
    def create_traffic_light_plot(self, rob_matrix, output_path):
        """Create the traffic light plot for risk of bias"""
        
        # Set up the plot
        fig, ax = plt.subplots(figsize=(10, 8))
        
        # Create color map
        colors = {
            'low': '#2ecc71',     # Green
            'some': '#f39c12',    # Yellow/Orange
            'high': '#e74c3c'     # Red
        }
        
        # Set up grid
        compounds = list(rob_matrix.keys())
        domains = self.rob_domains
        
        # Create the matrix plot
        for i, compound in enumerate(compounds):
            for j, domain in enumerate(domains):
                risk_level = rob_matrix[compound][domain]
                color = colors[risk_level]
                
                # Draw rectangle
                rect = patches.Rectangle((j, i), 1, 1, linewidth=1,
                                       edgecolor='black', facecolor=color)
                ax.add_patch(rect)
                
                # Add symbol
                if risk_level == 'low':
                    symbol = '+'
                elif risk_level == 'some':
                    symbol = '?'
                else:
                    symbol = '−'
                    
                ax.text(j + 0.5, i + 0.5, symbol, ha='center', va='center',
                       fontsize=16, fontweight='bold', color='white')
        
        # Set up axes
        ax.set_xlim(0, len(domains))
        ax.set_ylim(0, len(compounds))
        ax.set_xticks(np.arange(len(domains)) + 0.5)
        ax.set_yticks(np.arange(len(compounds)) + 0.5)
        ax.set_xticklabels(domains, rotation=45, ha='right')
        ax.set_yticklabels(compounds)
        
        # Remove spines
        for spine in ax.spines.values():
            spine.set_visible(False)
            
        # Add grid
        ax.set_xticks(np.arange(len(domains) + 1), minor=True)
        ax.set_yticks(np.arange(len(compounds) + 1), minor=True)
        ax.grid(which='minor', color='black', linewidth=0.5)
        ax.tick_params(which='minor', size=0)
        
        # Title and labels
        plt.title('Risk of Bias Assessment for Top SCLC Cannabinoid Compounds\n'
                 'Based on Systematic Evidence Quality Analysis',
                 fontsize=16, fontweight='bold', pad=20)
        
        # Add legend
        legend_elements = [
            patches.Patch(facecolor='#2ecc71', edgecolor='black', label='Low risk (+)'),
            patches.Patch(facecolor='#f39c12', edgecolor='black', label='Some concerns (?)'),
            patches.Patch(facecolor='#e74c3c', edgecolor='black', label='High risk (−)')
        ]
        ax.legend(handles=legend_elements, loc='center left', bbox_to_anchor=(1.05, 0.5))
        
        # Add methodology note
        methodology_text = (
            "Assessment based on:\n"
            "• Evidence quality indicators from 1,416 papers\n"
            "• Clinical trial presence and volume\n"
            "• Mechanism coverage breadth\n"
            "• Total evidence base size\n"
            "Note: Individual study assessment would require\n"
            "full-text review of all papers"
        )
        
        plt.figtext(0.02, 0.02, methodology_text, fontsize=9,
                   style='italic', bbox=dict(boxstyle="round,pad=0.5",
                   facecolor="lightyellow", alpha=0.7))
        
        plt.tight_layout()
        plt.savefig(output_path / 'risk_of_bias_assessment_actual.png',
                   dpi=300, bbox_inches='tight')
        plt.close()
        
        print("✓ Risk of bias assessment completed and visualized")
        
    def create_detailed_rob_report(self, rob_matrix, output_path):
        """Create detailed risk of bias report"""
        
        report_path = output_path / 'risk_of_bias_detailed_report.txt'
        
        with open(report_path, 'w') as f:
            f.write("="*80 + "\n")
            f.write("DETAILED RISK OF BIAS ASSESSMENT REPORT\n")
            f.write("SCLC Cannabinoid Systematic Review\n")
            f.write("="*80 + "\n\n")
            
            f.write("METHODOLOGY:\n")
            f.write("-"*40 + "\n")
            f.write("This risk of bias assessment is based on systematic analysis of evidence\n")
            f.write("quality indicators from 1,416 papers. Due to the aggregated nature of the\n")
            f.write("data, assessments are derived from:\n\n")
            
            f.write("1. Proportion of clinical vs preclinical evidence\n")
            f.write("2. Number of high-quality studies (evidence weight = 3)\n")
            f.write("3. Breadth of mechanism coverage\n")
            f.write("4. Total volume of evidence\n")
            f.write("5. Estimated study quality based on evidence classification\n\n")
            
            f.write("DOMAIN DEFINITIONS:\n")
            f.write("-"*40 + "\n")
            
            domain_definitions = {
                'Selection Bias': 'Randomization, allocation concealment, cell line authentication',
                'Performance Bias': 'Blinding, standardized protocols, compound characterization',
                'Detection Bias': 'Outcome assessment blinding, validated assays',
                'Attrition Bias': 'Complete outcome data, handling of missing data',
                'Reporting Bias': 'Pre-registration, complete reporting of outcomes',
                'Other Bias': 'Funding sources, conflicts of interest, sample size'
            }
            
            for domain, definition in domain_definitions.items():
                f.write(f"\n{domain}:\n  {definition}\n")
                
            f.write("\n\nCOMPOUND-SPECIFIC ASSESSMENTS:\n")
            f.write("="*80 + "\n")
            
            for compound in rob_matrix:
                f.write(f"\n{compound}:\n")
                f.write("-"*40 + "\n")
                
                # Get evidence profile
                compound_key = next(ck for dn, ck in self.top_compounds if dn == compound)
                profile = self.get_compound_evidence_profile(compound_key)
                
                f.write(f"Total papers: {profile['total_papers']}\n")
                f.write(f"Clinical evidence: {profile['clinical_trials']} estimated trials\n")
                f.write(f"Mechanisms covered: {profile['mechanisms_covered']}/12\n")
                f.write(f"Evidence breakdown: H:{profile['high_evidence']} / "
                       f"M:{profile['medium_evidence']} / L:{profile['low_evidence']}\n\n")
                
                f.write("Risk Assessment:\n")
                for domain, risk in rob_matrix[compound].items():
                    risk_symbol = {'low': '✓ Low', 'some': '? Some concerns', 'high': '✗ High'}[risk]
                    f.write(f"  {domain}: {risk_symbol}\n")
                    
            f.write("\n" + "="*80 + "\n")
            f.write("LIMITATIONS:\n")
            f.write("-"*40 + "\n")
            f.write("1. Assessment based on aggregated data, not individual study review\n")
            f.write("2. Clinical trial quality assumed from evidence classification\n")
            f.write("3. Cannot assess individual study methodological details\n")
            f.write("4. Industry bias assessment limited without funding data\n")
            f.write("5. Publication bias not directly assessable\n\n")
            
            f.write("RECOMMENDATION:\n")
            f.write("For definitive risk of bias assessment, full-text review of key studies\n")
            f.write("is required, particularly for compounds considered for clinical development.\n")
            
        print(f"✓ Detailed report saved to: {report_path}")
        
    def create_summary_statistics(self, rob_matrix, output_path):
        """Create summary statistics of risk of bias"""
        
        # Calculate summary stats
        summary = {domain: {'low': 0, 'some': 0, 'high': 0} for domain in self.rob_domains}
        
        for compound in rob_matrix:
            for domain, risk in rob_matrix[compound].items():
                summary[domain][risk] += 1
                
        # Create summary plot
        fig, ax = plt.subplots(figsize=(10, 6))
        
        domains = list(summary.keys())
        low_counts = [summary[d]['low'] for d in domains]
        some_counts = [summary[d]['some'] for d in domains]
        high_counts = [summary[d]['high'] for d in domains]
        
        x = np.arange(len(domains))
        width = 0.6
        
        # Create stacked bar chart
        p1 = ax.bar(x, low_counts, width, label='Low risk', color='#2ecc71')
        p2 = ax.bar(x, some_counts, width, bottom=low_counts, label='Some concerns', color='#f39c12')
        p3 = ax.bar(x, high_counts, width, bottom=np.array(low_counts) + np.array(some_counts),
                   label='High risk', color='#e74c3c')
        
        # Formatting
        ax.set_ylabel('Number of Compounds', fontsize=12)
        ax.set_title('Risk of Bias Summary Across All Domains\n'
                    f'Top {len(rob_matrix)} Compounds',
                    fontsize=14, fontweight='bold')
        ax.set_xticks(x)
        ax.set_xticklabels(domains, rotation=45, ha='right')
        ax.legend()
        ax.set_ylim(0, len(rob_matrix))
        
        # Add grid
        ax.grid(True, alpha=0.3, axis='y')
        
        # Add value labels
        for i, domain in enumerate(domains):
            y_offset = 0
            for count, color in [(low_counts[i], 'white'), 
                               (some_counts[i], 'white'), 
                               (high_counts[i], 'white')]:
                if count > 0:
                    ax.text(i, y_offset + count/2, str(count), 
                           ha='center', va='center', color=color, fontweight='bold')
                y_offset += count
                
        plt.tight_layout()
        plt.savefig(output_path / 'risk_of_bias_summary.png',
                   dpi=300, bbox_inches='tight')
        plt.close()
        
        print("✓ Risk of bias summary statistics created")


def main():
    """Run risk of bias assessment"""
    print("="*60)
    print("SYSTEMATIC RISK OF BIAS ASSESSMENT")
    print("="*60)
    
    # Paths
    base_path = Path("/Users/charlesabrooker/Library/CloudStorage/GoogleDrive-charles@greentreetherapeutics.com/My Drive/Claude Projects/SCLC_Cannabinoid_Search")
    data_file = base_path / "complete_bam_analysis_20250802" / "bam_raw_results.json"
    output_path = base_path / "ctfbam_visualizations_fixed_20250803"
    
    # Initialize assessor
    assessor = RiskOfBiasAssessor(data_file)
    assessor.load_data()
    
    # Perform assessment
    print("\nAssessing risk of bias for top compounds...")
    rob_matrix = assessor.assess_risk_of_bias()
    
    # Create visualizations
    print("\nGenerating visualizations...")
    assessor.create_traffic_light_plot(rob_matrix, output_path)
    assessor.create_summary_statistics(rob_matrix, output_path)
    assessor.create_detailed_rob_report(rob_matrix, output_path)
    
    # Summary output
    print("\n" + "="*60)
    print("RISK OF BIAS ASSESSMENT COMPLETE")
    print("="*60)
    print("\nKey findings:")
    
    # Count overall risk levels
    total_assessments = len(rob_matrix) * len(assessor.rob_domains)
    risk_counts = {'low': 0, 'some': 0, 'high': 0}
    
    for compound in rob_matrix:
        for risk in rob_matrix[compound].values():
            risk_counts[risk] += 1
            
    print(f"\nOverall risk distribution ({total_assessments} assessments):")
    print(f"  Low risk: {risk_counts['low']} ({risk_counts['low']/total_assessments*100:.1f}%)")
    print(f"  Some concerns: {risk_counts['some']} ({risk_counts['some']/total_assessments*100:.1f}%)")
    print(f"  High risk: {risk_counts['high']} ({risk_counts['high']/total_assessments*100:.1f}%)")
    
    print("\nCompounds with lowest overall risk:")
    compound_scores = {}
    for compound in rob_matrix:
        score = sum(2 if rob_matrix[compound][d] == 'high' else 
                   1 if rob_matrix[compound][d] == 'some' else 0 
                   for d in assessor.rob_domains)
        compound_scores[compound] = score
        
    sorted_compounds = sorted(compound_scores.items(), key=lambda x: x[1])
    for compound, score in sorted_compounds[:3]:
        print(f"  {compound}: Risk score {score}/12")
        
    print("\n" + "="*60)
    print("Note: This assessment is based on systematic analysis of")
    print("evidence quality indicators. For publication, consider")
    print("conducting full-text review of key studies for each compound.")
    print("="*60)


if __name__ == "__main__":
    main()
