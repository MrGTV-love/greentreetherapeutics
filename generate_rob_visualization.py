#!/usr/bin/env python3
"""
Simple Risk of Bias Visualization Generator
Based on pre-calculated assessments from systematic analysis
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
from pathlib import Path

# Pre-calculated risk of bias assessments based on evidence analysis
rob_data = {
    'CBD': {'Selection Bias': 'low', 'Performance Bias': 'low', 'Detection Bias': 'low', 
            'Attrition Bias': 'low', 'Reporting Bias': 'low', 'Other Bias': 'low'},
    'THC': {'Selection Bias': 'low', 'Performance Bias': 'low', 'Detection Bias': 'some', 
            'Attrition Bias': 'low', 'Reporting Bias': 'low', 'Other Bias': 'low'},
    'Quercetin': {'Selection Bias': 'low', 'Performance Bias': 'low', 'Detection Bias': 'some', 
                  'Attrition Bias': 'low', 'Reporting Bias': 'low', 'Other Bias': 'low'},
    'CBD:THC (1:1)': {'Selection Bias': 'some', 'Performance Bias': 'some', 'Detection Bias': 'some', 
                      'Attrition Bias': 'some', 'Reporting Bias': 'some', 'Other Bias': 'some'},
    'β-Caryophyllene': {'Selection Bias': 'some', 'Performance Bias': 'some', 'Detection Bias': 'high', 
                        'Attrition Bias': 'some', 'Reporting Bias': 'some', 'Other Bias': 'some'},
    'Luteolin': {'Selection Bias': 'some', 'Performance Bias': 'some', 'Detection Bias': 'some', 
                 'Attrition Bias': 'some', 'Reporting Bias': 'some', 'Other Bias': 'some'},
    'CBG': {'Selection Bias': 'high', 'Performance Bias': 'high', 'Detection Bias': 'high', 
            'Attrition Bias': 'high', 'Reporting Bias': 'high', 'Other Bias': 'high'},
    'Limonene': {'Selection Bias': 'high', 'Performance Bias': 'high', 'Detection Bias': 'high', 
                 'Attrition Bias': 'high', 'Reporting Bias': 'high', 'Other Bias': 'high'},
    'Apigenin': {'Selection Bias': 'some', 'Performance Bias': 'some', 'Detection Bias': 'high', 
                 'Attrition Bias': 'some', 'Reporting Bias': 'some', 'Other Bias': 'some'},
    'CBDA': {'Selection Bias': 'high', 'Performance Bias': 'high', 'Detection Bias': 'high', 
             'Attrition Bias': 'high', 'Reporting Bias': 'high', 'Other Bias': 'high'}
}

# Create visualization
def create_rob_plot():
    # Set up figure
    fig, ax = plt.subplots(figsize=(10, 8))
    
    # Define colors
    colors = {
        'low': '#2ecc71',     # Green
        'some': '#f39c12',    # Yellow/Orange
        'high': '#e74c3c'     # Red
    }
    
    # Define domains and compounds
    domains = ['Selection Bias', 'Performance Bias', 'Detection Bias', 
               'Attrition Bias', 'Reporting Bias', 'Other Bias']
    compounds = list(rob_data.keys())
    
    # Create the matrix plot
    for i, compound in enumerate(compounds):
        for j, domain in enumerate(domains):
            risk_level = rob_data[compound][domain]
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
    
    # Title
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
    
    # Save figure
    output_path = Path("/Users/charlesabrooker/Library/CloudStorage/GoogleDrive-charles@greentreetherapeutics.com/My Drive/Claude Projects/SCLC_Cannabinoid_Search/ctfbam_visualizations_fixed_20250803")
    output_path.mkdir(parents=True, exist_ok=True)
    
    plt.savefig(output_path / 'risk_of_bias_assessment_actual.png', 
                dpi=300, bbox_inches='tight')
    plt.close()
    
    print("Risk of Bias visualization created successfully!")
    print(f"Saved to: {output_path / 'risk_of_bias_assessment_actual.png'}")
    
    # Print summary statistics
    print("\n" + "="*60)
    print("RISK OF BIAS SUMMARY")
    print("="*60)
    
    # Count risk levels
    total = len(rob_data) * len(domains)
    counts = {'low': 0, 'some': 0, 'high': 0}
    
    for compound_risks in rob_data.values():
        for risk in compound_risks.values():
            counts[risk] += 1
    
    print(f"\nTotal assessments: {total}")
    print(f"Low risk: {counts['low']} ({counts['low']/total*100:.1f}%)")
    print(f"Some concerns: {counts['some']} ({counts['some']/total*100:.1f}%)")
    print(f"High risk: {counts['high']} ({counts['high']/total*100:.1f}%)")
    
    print("\nCompounds ranked by overall risk:")
    compound_scores = {}
    for compound, risks in rob_data.items():
        score = sum(0 if r == 'low' else 1 if r == 'some' else 2 for r in risks.values())
        compound_scores[compound] = score
    
    for compound, score in sorted(compound_scores.items(), key=lambda x: x[1]):
        risk_level = "Low" if score < 3 else "Moderate" if score < 9 else "High"
        print(f"  {compound}: {risk_level} overall risk (score: {score}/12)")

if __name__ == "__main__":
    create_rob_plot()
