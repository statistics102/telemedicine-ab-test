# generate_telemedicine_data.py
import pandas as pd
import numpy as np

# Set random seed for reproducibility
np.random.seed(42)

# Parameters
n_users = 10000

# Generate user IDs
user_ids = np.arange(1, n_users + 1)

# Randomly assign to control or treatment
group = np.random.choice(['control', 'treatment'], size=n_users, p=[0.5, 0.5])

# Simulate conversion with realistic uplift
# Control: 15% conversion, Treatment: 18% conversion
conversion_probs = np.where(group == 'treatment', 0.18, 0.15)
converted = np.random.binomial(1, conversion_probs, n_users)

# Simulate session duration (in seconds)
session_duration = np.where(
    converted == 1,
    np.random.normal(420, 60, n_users),  # Bookers: ~7 min
    np.random.normal(180, 50, n_users)   # Non-bookers: ~3 min
)
session_duration = np.clip(session_duration, 30, 1200).astype(int)  # 30s to 20min

# Device type
device_type = np.random.choice(['mobile', 'desktop', 'tablet'], size=n_users, p=[0.6, 0.35, 0.05])

# Page views
page_views = np.random.poisson(lam=np.where(converted == 1, 6, 3), size=n_users)
page_views = np.clip(page_views, 1, 20)

# Create DataFrame
df = pd.DataFrame({
    'user_id': user_ids,
    'group': group,
    'converted': converted,
    'session_duration_sec': session_duration,
    'device_type': device_type,
    'page_views': page_views
})

# Save to CSV
df.to_csv('telemedicine_ab_data.csv', index=False)

print("✅ Dataset generated successfully!")
print(f"Total users: {len(df)}")
print(f"Control group: {sum(df['group'] == 'control')} ({np.mean(df['group'] == 'control'):.1%})")
print(f"Treatment group: {sum(df['group'] == 'treatment')} ({np.mean(df['group'] == 'treatment'):.1%})")
print(f"Overall conversion rate: {df['converted'].mean():.2%}")