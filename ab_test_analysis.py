# ab_test_analysis.py
"""
A/B Test Analysis for Telemedicine App Conversion Rate
Author: Dr. Mohamed Ebrahim
Purpose: Evaluate if a new UI feature increases consultation booking rate.
"""

import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Ensure plots are saved correctly
plt.rcParams.update({'font.size': 12})

def simulate_data(n_users=10000, seed=42):
    """Simulate A/B test data for telemedicine app"""
    np.random.seed(seed)
    group = np.random.choice(['control', 'treatment'], size=n_users)
    # Control: 15% conversion, Treatment: 18% conversion
    conversion = np.where(
        group == 'treatment',
        np.random.binomial(1, 0.18, n_users),
        np.random.binomial(1, 0.15, n_users)
    )
    df = pd.DataFrame({'group': group, 'converted': conversion})
    return df

def analyze_ab_test(df):
    """Perform statistical analysis of A/B test"""
    # Conversion rates
    control_cr = df[df['group'] == 'control']['converted'].mean()
    treatment_cr = df[df['group'] == 'treatment']['converted'].mean()
    lift = (treatment_cr - control_cr) / control_cr

    # Chi-square test
    contingency = pd.crosstab(df['group'], df['converted'])
    chi2, p_value, dof, expected = stats.chi2_contingency(contingency)

    results = {
        'control_conversion': control_cr,
        'treatment_conversion': treatment_cr,
        'relative_lift': lift,
        'p_value': p_value,
        'is_significant': p_value < 0.05
    }
    return results, contingency

def plot_results(df, results, filename='ab_test_results.png'):
    """Create a professional bar chart"""
    plt.figure(figsize=(8, 5))
    sns.set_style("whitegrid")
    ax = sns.barplot(data=df, x='group', y='converted', 
                     palette=['#1f77b4', '#2ca02c'], ci=None)
    
    # Add value labels
    for i, group in enumerate(['control', 'treatment']):
        cr = results[f'{group}_conversion']
        ax.text(i, cr + 0.005, f'{cr:.1%}', 
                ha='center', va='bottom', fontweight='bold')
    
    plt.title('A/B Test: Consultation Booking Rate\n(Telemedicine App)', fontsize=14, pad=20)
    plt.ylabel('Conversion Rate')
    plt.xlabel('Group')
    plt.ylim(0, max(results['control_conversion'], results['treatment_conversion']) * 1.2)
    
    # Save with high quality
    plt.tight_layout()
    plt.savefig(filename, dpi=200, bbox_inches='tight')
    plt.close()
    print(f"✅ Plot saved as '{filename}'")

def main():
    print("🔬 A/B Test Analysis for Telemedicine App")
    print("=" * 50)
    
    # Load or simulate data
    if os.path.exists('telemedicine_ab_data.csv'):
        df = pd.read_csv('telemedicine_ab_data.csv')
        print("📊 Loaded existing data.")
    else:
        df = simulate_data()
        df.to_csv('telemedicine_ab_data.csv', index=False)
        print("📊 Simulated new dataset and saved as 'telemedicine_ab_data.csv'")
    
    # Analyze
    results, contingency = analyze_ab_test(df)
    
    # Print results
    print(f"\n📈 Results:")
    print(f"Control conversion:    {results['control_conversion']:.2%}")
    print(f"Treatment conversion:  {results['treatment_conversion']:.2%}")
    print(f"Relative lift:         {results['relative_lift']:.2%}")
    print(f"P-value:               {results['p_value']:.4f}")
    print(f"\n✅ Statistically significant: {'YES' if results['is_significant'] else 'NO'}")
    
    # Visualize
    plot_results(df, results)
    
    # Save summary
    with open('summary.txt', 'w') as f:
        f.write(f"Control Conversion: {results['control_conversion']:.2%}\n")
        f.write(f"Treatment Conversion: {results['treatment_conversion']:.2%}\n")
        f.write(f"Relative Lift: {results['relative_lift']:.2%}\n")
        f.write(f"P-value: {results['p_value']:.4f}\n")
        f.write(f"Significant: {'YES' if results['is_significant'] else 'NO'}\n")
    print("\n📄 Summary saved as 'summary.txt'")

if __name__ == "__main__":
    main()