#!/usr/bin/env python3
"""
Generate professional charts and visualizations for David Nass prospectus
"""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch
import seaborn as sns

# Set style
sns.set_style("whitegrid")
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['Arial', 'Helvetica']

# Brand colors
NAVY = '#1a365d'
GOLD = '#b8860b'
LIGHT_GRAY = '#e2e8f0'
CHARCOAL = '#2d3748'

# Create output directory
import os
os.makedirs('/home/ubuntu/david_nash_prospectus/assets/charts', exist_ok=True)

# 1. Money Supply M3 Chart (Eurozone)
def create_m3_chart():
    years = np.array([1999, 2002, 2005, 2008, 2011, 2014, 2017, 2020, 2023, 2025])
    m3_billions = np.array([4500, 5800, 7200, 9500, 9800, 10500, 11800, 14200, 15800, 16500])
    
    fig, ax = plt.subplots(figsize=(12, 6), facecolor='white')
    ax.plot(years, m3_billions, color=NAVY, linewidth=3, marker='o', markersize=8, 
            markerfacecolor=GOLD, markeredgecolor=NAVY, markeredgewidth=2)
    ax.fill_between(years, m3_billions, alpha=0.2, color=NAVY)
    
    # Highlight 2020 spike
    ax.axvline(x=2020, color='red', linestyle='--', linewidth=2, alpha=0.5)
    ax.text(2020, 15000, '2020 Spike\n+12% Growth', fontsize=11, color='red', 
            ha='center', weight='bold')
    
    ax.set_xlabel('Year', fontsize=14, weight='bold', color=CHARCOAL)
    ax.set_ylabel('M3 Money Supply (Billions €)', fontsize=14, weight='bold', color=CHARCOAL)
    ax.set_title('Eurozone Money Supply M3 Growth (1999-2025)', fontsize=16, weight='bold', 
                 color=NAVY, pad=20)
    ax.grid(True, alpha=0.3)
    ax.set_facecolor('#f8f9fa')
    
    plt.tight_layout()
    plt.savefig('/home/ubuntu/david_nash_prospectus/assets/charts/m3_money_supply.png', 
                dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ M3 Money Supply chart created")

# 2. Portfolio Allocation Chart
def create_allocation_chart():
    categories = ['Precious\nMetals', 'Equities', 'Crypto\nAssets', 'Real Estate\nBacked', 'Cash\nReserves']
    percentages = [30, 35, 15, 15, 5]
    colors = [GOLD, NAVY, '#0f4c5c', '#4a5568', LIGHT_GRAY]
    
    fig, ax = plt.subplots(figsize=(10, 10), facecolor='white')
    wedges, texts, autotexts = ax.pie(percentages, labels=categories, autopct='%1.0f%%',
                                        colors=colors, startangle=90, textprops={'fontsize': 13},
                                        wedgeprops={'edgecolor': 'white', 'linewidth': 3})
    
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_weight('bold')
        autotext.set_fontsize(14)
    
    for text in texts:
        text.set_weight('bold')
        text.set_fontsize(12)
        text.set_color(CHARCOAL)
    
    ax.set_title('Strategic Asset Allocation', fontsize=18, weight='bold', color=NAVY, pad=20)
    
    plt.tight_layout()
    plt.savefig('/home/ubuntu/david_nash_prospectus/assets/charts/portfolio_allocation.png', 
                dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Portfolio Allocation chart created")

# 3. Historical Performance Chart
def create_performance_chart():
    years = np.array([2018, 2019, 2020, 2021, 2022, 2023, 2024])
    returns = np.array([18, 22, 28, 31, 15, 25, 27])
    
    fig, ax = plt.subplots(figsize=(12, 6), facecolor='white')
    bars = ax.bar(years, returns, color=NAVY, edgecolor=GOLD, linewidth=2, width=0.6)
    
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{height}%', ha='center', va='bottom', fontsize=12, weight='bold', color=NAVY)
    
    # Add average line
    avg = np.mean(returns)
    ax.axhline(y=avg, color=GOLD, linestyle='--', linewidth=2, label=f'Average: {avg:.1f}%')
    
    ax.set_xlabel('Year', fontsize=14, weight='bold', color=CHARCOAL)
    ax.set_ylabel('Annual Return (%)', fontsize=14, weight='bold', color=CHARCOAL)
    ax.set_title('Historical Investment Performance (2018-2024)', fontsize=16, weight='bold', 
                 color=NAVY, pad=20)
    ax.legend(fontsize=12, loc='upper left')
    ax.grid(True, alpha=0.3, axis='y')
    ax.set_facecolor('#f8f9fa')
    ax.set_ylim(0, 35)
    
    plt.tight_layout()
    plt.savefig('/home/ubuntu/david_nash_prospectus/assets/charts/historical_performance.png', 
                dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Historical Performance chart created")

# 4. Risk vs Return Chart
def create_risk_return_chart():
    fig, ax = plt.subplots(figsize=(10, 8), facecolor='white')
    
    # Investment types
    investments = [
        ('Savings Account', 0.5, 1, 150),
        ('Government Bonds', 2, 3, 150),
        ('Index Funds', 8, 7, 200),
        ('David Nass Portfolio', 15, 23, 300),
        ('Individual Stocks', 20, 12, 150),
        ('Crypto Only', 35, 15, 150)
    ]
    
    for name, risk, return_val, size in investments:
        if 'David Nass' in name:
            color = GOLD
            edge = NAVY
            zorder = 10
        else:
            color = LIGHT_GRAY
            edge = CHARCOAL
            zorder = 5
        
        ax.scatter(risk, return_val, s=size*3, c=color, edgecolors=edge, 
                  linewidth=2, alpha=0.8, zorder=zorder)
        ax.annotate(name, (risk, return_val), xytext=(10, 10), 
                   textcoords='offset points', fontsize=10, weight='bold',
                   bbox=dict(boxstyle='round,pad=0.5', facecolor='white', 
                            edgecolor=edge, alpha=0.9))
    
    ax.set_xlabel('Risk Level (Volatility)', fontsize=14, weight='bold', color=CHARCOAL)
    ax.set_ylabel('Expected Annual Return (%)', fontsize=14, weight='bold', color=CHARCOAL)
    ax.set_title('Risk-Return Profile Comparison', fontsize=16, weight='bold', 
                 color=NAVY, pad=20)
    ax.grid(True, alpha=0.3)
    ax.set_facecolor('#f8f9fa')
    ax.set_xlim(-2, 40)
    ax.set_ylim(0, 28)
    
    plt.tight_layout()
    plt.savefig('/home/ubuntu/david_nash_prospectus/assets/charts/risk_return.png', 
                dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Risk-Return chart created")

# 5. Inflation Impact Chart
def create_inflation_chart():
    years = np.arange(0, 11)
    purchasing_power_low = 100 * (0.98 ** years)  # 2% inflation
    purchasing_power_high = 100 * (0.95 ** years)  # 5% inflation
    
    fig, ax = plt.subplots(figsize=(12, 6), facecolor='white')
    ax.plot(years, purchasing_power_low, color=NAVY, linewidth=3, 
            marker='o', markersize=6, label='2% Inflation')
    ax.plot(years, purchasing_power_high, color='red', linewidth=3, 
            marker='s', markersize=6, label='5% Inflation')
    ax.fill_between(years, purchasing_power_low, purchasing_power_high, 
                    alpha=0.2, color='red')
    
    ax.set_xlabel('Years', fontsize=14, weight='bold', color=CHARCOAL)
    ax.set_ylabel('Purchasing Power (€)', fontsize=14, weight='bold', color=CHARCOAL)
    ax.set_title('Erosion of €100 Purchasing Power Over Time', fontsize=16, weight='bold', 
                 color=NAVY, pad=20)
    ax.legend(fontsize=12, loc='upper right')
    ax.grid(True, alpha=0.3)
    ax.set_facecolor('#f8f9fa')
    
    plt.tight_layout()
    plt.savefig('/home/ubuntu/david_nash_prospectus/assets/charts/inflation_impact.png', 
                dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Inflation Impact chart created")

# Generate all charts
if __name__ == '__main__':
    print("Generating professional charts...")
    create_m3_chart()
    create_allocation_chart()
    create_performance_chart()
    create_risk_return_chart()
    create_inflation_chart()
    print("\n✅ All charts generated successfully!")
