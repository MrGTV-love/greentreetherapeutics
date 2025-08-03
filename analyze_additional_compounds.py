#!/usr/bin/env python3
"""
Analyze BAM data for additional relevant compounds
"""

import json
from pathlib import Path

def analyze_additional_compounds():
    """Identify and report on additional relevant compounds"""
    
    # Load data
    base_path = Path("/Users/charlesabrooker/Library/CloudStorage/GoogleDrive-charles@greentreetherapeutics.com/My Drive/Claude Projects/SCLC_Cannabinoid_Search")
    data_file = base_path / "complete_bam_analysis_20250802" / "bam_raw_results.json"
    
    with open(data_file, 'r') as f:
        data = json.load(f)
    
    print("="*60)
    print("ADDITIONAL RELEVANT COMPOUNDS ANALYSIS")
    print("="*60)
    
    # Get all compounds and their total papers
    compound_counts = data['compound_counts']
    
    # Identify compounds not in the priority list but with significant evidence
    priority_compounds = [
        'cannabinoids:CBD', 'cannabinoids:THC', 'cannabinoids:CBG', 
        'cannabinoids:CBC', 'cannabinoids:CBN', 'cannabinoids:CBDA',
        'terpenes:Caryophyllene', 'terpenes:Limonene', 'terpenes:Linalool',
        'terpenes:Pinene', 'terpenes:Myrcene', 'terpenes:Humulene',
        'flavonoids:Quercetin', 'flavonoids:Kaempferol', 'flavonoids:Luteolin',
        'flavonoids:Apigenin', 'flavonoids:Catechin', 'flavonoids:Rutin'
    ]
    
    # Find additional compounds with significant evidence (>5 papers)
    additional_compounds = {
        comp: count for comp, count in compound_counts.items() 
        if comp not in priority_compounds and count > 5
    }
    
    # Sort by paper count
    additional_compounds = dict(sorted(additional_compounds.items(), 
                                     key=lambda x: x[1], reverse=True))
    
    print("\n1. ADDITIONAL COMPOUNDS WITH SIGNIFICANT EVIDENCE (>5 papers):")
    print("-" * 60)
    
    for compound, count in additional_compounds.items():
        # Analyze mechanism coverage
        mechanisms_covered = 0
        key_mechanisms = []
        
        for mechanism, mech_data in data['bam_matrix'].items():
            if compound in mech_data:
                mechanisms_covered += 1
                if mech_data[compound]['count'] > 2:
                    key_mechanisms.append(mechanism)
        
        print(f"\n{compound}:")
        print(f"  - Total papers: {count}")
        print(f"  - Mechanisms covered: {mechanisms_covered}/12")
        print(f"  - Key mechanisms: {', '.join(key_mechanisms[:3])}")
        
        # Get evidence quality
        max_evidence = 0
        for mechanism, mech_data in data['bam_matrix'].items():
            if compound in mech_data:
                evidence = mech_data[compound].get('max_evidence_weight', 0)
                max_evidence = max(max_evidence, evidence)
        
        evidence_quality = ['None', 'Low (In vitro)', 'Medium (In vivo)', 'High (Clinical)'][max_evidence]
        print(f"  - Best evidence quality: {evidence_quality}")
    
    # Analyze compound combinations
    print("\n\n2. COMPOUND COMBINATIONS IN THE DATA:")
    print("-" * 60)
    
    # Look for papers studying multiple compounds (indicated by Generic categories)
    generic_counts = {
        'Cannabinoid combinations': compound_counts.get('cannabinoids:Generic', 0),
        'Terpene combinations': compound_counts.get('terpenes:Generic', 0),
        'Flavonoid combinations': compound_counts.get('flavonoids:Generic', 0)
    }
    
    for combo_type, count in generic_counts.items():
        print(f"{combo_type}: {count} papers")
    
    # Specific compound insights
    print("\n\n3. NOTABLE FINDINGS FOR PRIORITY COMPOUNDS:")
    print("-" * 60)
    
    notable_findings = {
        'cannabinoids:CBD': 'Most studied cannabinoid with clinical evidence',
        'cannabinoids:THC': 'Second most studied, dosing challenges noted',
        'cannabinoids:CBC': 'Emerging evidence for CSC targeting',
        'flavonoids:Quercetin': 'Highest flavonoid evidence, broad mechanisms',
        'terpenes:Caryophyllene': 'CB2 selective, anti-inflammatory',
        'other_natural:Resveratrol': 'Significant crossover compound',
        'other_natural:Curcumin': 'Well-studied natural compound',
        'cannabinoids:WIN55212': 'Synthetic cannabinoid with preclinical data'
    }
    
    for compound, note in notable_findings.items():
        if compound in compound_counts:
            count = compound_counts[compound]
            print(f"\n{compound}: {count} papers")
            print(f"  Note: {note}")
            
            # Find top mechanisms
            top_mechanisms = []
            for mechanism, mech_data in data['bam_matrix'].items():
                if compound in mech_data and mech_data[compound]['count'] > 0:
                    top_mechanisms.append((mechanism, mech_data[compound]['count']))
            
            top_mechanisms.sort(key=lambda x: x[1], reverse=True)
            if top_mechanisms:
                print(f"  Top mechanisms: {', '.join([f'{m[0]} ({m[1]})' for m in top_mechanisms[:3]])}")
    
    # Research gaps
    print("\n\n4. IDENTIFIED RESEARCH GAPS:")
    print("-" * 60)
    
    understudied = [
        ('cannabinoids:THCV', 'Potential metabolic effects'),
        ('cannabinoids:CBDV', 'Anti-epileptic properties'),
        ('terpenes:Bisabolol', 'Anti-inflammatory, wound healing'),
        ('terpenes:Geraniol', 'Neuroprotective effects'),
        ('flavonoids:Hesperidin', 'CSC targeting potential'),
        ('flavonoids:Myricetin', 'Strong antioxidant')
    ]
    
    for compound, potential in understudied:
        count = compound_counts.get(compound, 0)
        if count < 5:
            print(f"{compound}: Only {count} papers")
            print(f"  Potential: {potential}")
            print()
    
    print("="*60)
    print("RECOMMENDATIONS FOR MANUSCRIPT:")
    print("="*60)
    print("\n1. Highlight that 'Generic' categories indicate combination studies")
    print("2. Note synthetic cannabinoids (WIN55212, JWH compounds) as research tools")
    print("3. Emphasize the research gap in rare cannabinoids (THCV, CBDV)")
    print("4. Consider including crossover compounds (resveratrol, curcumin) in discussion")
    print("5. Point out the lack of terpene clinical evidence as a major gap")
    print("\n" + "="*60)

if __name__ == "__main__":
    analyze_additional_compounds()
