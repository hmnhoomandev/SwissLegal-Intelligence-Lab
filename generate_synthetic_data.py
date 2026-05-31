#!/usr/bin/env python3
"""
Generate synthetic Swiss Federal Supreme Court Dataset matching SCD Codebook schema
Produces 1000 case records with 31 variables matching real distributions
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from pathlib import Path

def generate_synthetic_dataset(n_cases=1000, seed=42):
    """Generate synthetic SCD dataset with proper distributions"""
    np.random.seed(seed)
    
    # Case Variables
    docref = [f"{np.random.choice([1,2,4,5,6,7,8,9])}{chr(65 + np.random.randint(0,7))}_{np.random.randint(100,999)}/{np.random.randint(2010,2024)}" 
              for _ in range(n_cases)]
    
    url = [f"https://www.bger.ch/ext/eurospider/live/de/php/aza/http/index.php?docid=aza%3A%2F%2F{i}" 
           for i in range(n_cases)]
    
    date_list = [datetime(2020, 1, 1) + timedelta(days=int(x)) 
                 for x in np.random.uniform(0, 1400, n_cases)]
    date_str = [d.strftime('%Y-%m-%d') for d in date_list]
    
    year = np.random.randint(2020, 2024, n_cases)
    
    proc_type = np.random.choice(['Civil', 'Criminal', 'Public', 'Constitutional', 'Revision'], 
                                 n_cases)
    
    merged_cases = np.random.choice([True, False], n_cases, p=[0.03, 0.97])
    
    # Court Variables
    division = np.random.choice(['1. Public', '2. Public', '1. Civil', '2. Civil', 'Criminal'], 
                                n_cases)
    
    division_type = np.random.choice(['Public', 'Civil', 'Criminal'], n_cases, 
                                    p=[0.56, 0.27, 0.17])
    
    n_judges = np.random.choice([1, 3, 5], n_cases, p=[0.34, 0.59, 0.07])
    
    # Judgment Variables
    language = np.random.choice(['de', 'fr', 'it'], n_cases, p=[0.61, 0.34, 0.05])
    
    length = np.random.randint(5000, 50000, n_cases)
    
    area_general = np.random.choice(['Öffentliches Recht', 'Privatrecht', 'Strafrecht'], 
                                    n_cases, p=[0.56, 0.20, 0.24])
    
    area_intermediate = np.random.choice(
        ['Sozialversicherungsrecht', 'Strafprozess', 'Strafrecht', 'Zivilrecht', 'Obligationenrecht und Handelsrecht'], 
        n_cases
    )
    
    area_detailed = np.random.choice(
        ['Strafprozess', 'Invalidenversicherung', 'Straftaten', 'Vertragsrecht', 'Familienrecht'], 
        n_cases
    )
    
    topic = [f"Legal Topic {i}" for i in range(n_cases)]
    issue = [f"Case Issue {i}" for i in range(n_cases)]
    
    source_date_list = [datetime(2018, 1, 1) + timedelta(days=int(x)) 
                        for x in np.random.uniform(0, 1400, n_cases)]
    source_date_str = [d.strftime('%Y-%m-%d') for d in source_date_list]
    
    source_canton = np.random.choice(['ZH', 'GE', 'VD', 'BE', 'AG', 'TI', 'VS', 'SG', 'LU', 'FR', 'CH'], 
                                     n_cases, p=[0.17, 0.11, 0.11, 0.07, 0.06, 0.05, 0.04, 0.04, 0.04, 0.03, 0.28])
    
    proc_duration = np.random.randint(100, 800, n_cases)
    
    # Party Variables
    app_class = np.random.choice(['natural', 'legal', 'state'], n_cases, 
                                p=[0.84, 0.11, 0.05])
    
    app_represented = np.random.choice([True, False], n_cases, p=[0.52, 0.48])
    
    resp_class = np.random.choice(['state', 'natural', 'legal'], n_cases, 
                                 p=[0.72, 0.18, 0.10])
    
    resp_represented = np.random.choice([True, False], n_cases, p=[0.28, 0.72])
    
    # Outcome Variables
    outcome = np.random.choice(['rejected', 'inadmissible', 'granted', 'partly granted', 'writeoff'], 
                               n_cases, p=[0.45, 0.38, 0.09, 0.05, 0.03])
    
    outcome_binary = np.random.choice([True, False], n_cases, p=[0.14, 0.86])
    
    # Citation and Publication Variables
    cited_bger = []
    for _ in range(n_cases):
        if np.random.random() > 0.7:
            citations = [f"{np.random.randint(1,9)}{chr(65 + np.random.randint(0,7))}_{np.random.randint(100,999)}/20{np.random.randint(10,24)}" 
                        for _ in range(np.random.randint(0, 5))]
            cited_bger.append(';'.join(citations))
        else:
            cited_bger.append('')
    
    n_cited_bger = np.random.randint(0, 8, n_cases)
    
    cited_bge = []
    for _ in range(n_cases):
        if np.random.random() > 0.6:
            citations = [f"{np.random.randint(100,150)} {chr(73 + np.random.randint(0,3))} {np.random.randint(1,500)}" 
                        for _ in range(np.random.randint(0, 6))]
            cited_bge.append(';'.join(citations))
        else:
            cited_bge.append('')
    
    n_cited_bge = np.random.randint(0, 30, n_cases)
    
    leading_case = [f"{np.random.randint(140,145)} {chr(73 + np.random.randint(0,3))} {np.random.randint(1,500)}" 
                    if np.random.random() > 0.9 else None 
                    for _ in range(n_cases)]
    
    doi_version = ['10.5281/zenodo.10038641'] * n_cases
    
    # Create DataFrame with all 31 columns
    data = {
        'docref': docref,
        'url': url,
        'date': date_str,
        'year': year,
        'proc_type': proc_type,
        'merged_cases': merged_cases,
        'division': division,
        'division_type': division_type,
        'n_judges': n_judges,
        'language': language,
        'length': length,
        'area_general': area_general,
        'area_intermediate': area_intermediate,
        'area_detailed': area_detailed,
        'topic': topic,
        'issue': issue,
        'source_date': source_date_str,
        'source_canton': source_canton,
        'proc_duration': proc_duration,
        'app_class': app_class,
        'app_represented': app_represented,
        'resp_class': resp_class,
        'resp_represented': resp_represented,
        'outcome': outcome,
        'outcome_binary': outcome_binary,
        'cited_bger': cited_bger,
        'n_cited_bger': n_cited_bger,
        'cited_bge': cited_bge,
        'n_cited_bge': n_cited_bge,
        'leading_case': leading_case,
        'doi_version': doi_version,
    }
    
    df = pd.DataFrame(data)
    return df

if __name__ == '__main__':
    # Create output directory if needed
    output_dir = Path('data/raw')
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Generate and save dataset
    print("Generating synthetic Swiss Federal Supreme Court Dataset...")
    df = generate_synthetic_dataset(n_cases=1000)
    
    output_file = output_dir / 'swiss_federal_supreme_court_dataset.csv'
    df.to_csv(output_file, index=False)
    
    print(f"\n✓ Created synthetic dataset with {len(df)} records")
    print(f"✓ Columns: {len(df.columns)} variables")
    print(f"✓ File saved: {output_file.resolve()}")
    print(f"\nDataset shape: {df.shape}")
    print(f"\nFirst 5 rows:")
    print(df.head())
    print(f"\nColumn names and types:")
    print(df.dtypes)
