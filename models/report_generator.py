import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
import os

CHART_DIR = "static/charts"

class ReportGenerator:
    def __init__(self, deals_data):
        self.df = pd.DataFrame(deals_data) if deals_data else pd.DataFrame()

    def _save(self, fig, filename):
        os.makedirs(CHART_DIR, exist_ok=True)
        path = os.path.join(CHART_DIR, filename)
        fig.savefig(path, bbox_inches='tight', dpi=100, facecolor='#f8f9fa')
        plt.close(fig)
        return filename

    def stage_funnel_chart(self, stages_dict):
        fig, ax = plt.subplots(figsize=(8, 4), facecolor='#f8f9fa')
        ax.set_facecolor('#f8f9fa')
        stages = list(stages_dict.keys())
        counts = list(stages_dict.values())
        colors = ['#3498db','#2ecc71','#e74c3c','#f39c12','#9b59b6'][:len(stages)]
        bars = ax.bar(stages, counts, color=colors, edgecolor='white', width=0.5)
        for bar, val in zip(bars, counts):
            ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
                    str(val), ha='center', fontsize=11, fontweight='bold')
        ax.set_ylabel('Number of deals', fontsize=11)
        ax.set_title('Deals by stage', fontsize=13, fontweight='bold', pad=12)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        plt.tight_layout()
        return self._save(fig, "stage_funnel.png")

    def revenue_by_rep_chart(self, rep_revenue):
        fig, ax = plt.subplots(figsize=(8, 4), facecolor='#f8f9fa')
        ax.set_facecolor('#f8f9fa')
        reps = list(rep_revenue.keys())
        values = list(rep_revenue.values())
        ax.barh(reps, values, color='#2ecc71', edgecolor='white', height=0.5)
        for i, val in enumerate(values):
            ax.text(val + 100, i, f'₹{val:,.0f}', va='center', fontsize=10)
        ax.set_xlabel('Revenue (₹)', fontsize=11)
        ax.set_title('Revenue by sales rep', fontsize=13, fontweight='bold', pad=12)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        plt.tight_layout()
        return self._save(fig, "revenue_rep.png")

    def deal_value_distribution(self):
        if self.df.empty or 'value' not in self.df.columns:
            return None
        fig, ax = plt.subplots(figsize=(8, 4), facecolor='#f8f9fa')
        ax.set_facecolor('#f8f9fa')
        ax.hist(self.df['value'], bins=10, color='#3498db', edgecolor='white')
        ax.set_xlabel('Deal value (₹)', fontsize=11)
        ax.set_ylabel('Number of deals', fontsize=11)
        ax.set_title('Deal value distribution', fontsize=13, fontweight='bold', pad=12)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        plt.tight_layout()
        return self._save(fig, "deal_distribution.png")

    def win_rate_by_rep_chart(self, deals_data):
        if not deals_data:
            return None
        df = pd.DataFrame(deals_data)
        if 'rep_name' not in df.columns or 'is_won' not in df.columns:
            return None
        grouped = df.groupby('rep_name')['is_won'].apply(
            lambda x: round(x.sum() / len(x) * 100, 1)
        ).reset_index()
        grouped.columns = ['rep_name', 'win_rate']
        fig, ax = plt.subplots(figsize=(8, 4), facecolor='#f8f9fa')
        ax.set_facecolor('#f8f9fa')
        colors = ['#2ecc71' if v >= 50 else '#e74c3c' for v in grouped['win_rate']]
        bars = ax.bar(grouped['rep_name'], grouped['win_rate'],
                      color=colors, edgecolor='white', width=0.5)
        for bar, val in zip(bars, grouped['win_rate']):
            ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                    f'{val}%', ha='center', fontsize=10, fontweight='bold')
        ax.set_ylabel('Win rate (%)', fontsize=11)
        ax.set_title('Win rate by sales rep', fontsize=13, fontweight='bold', pad=12)
        ax.axhline(y=50, color='gray', linestyle='--', linewidth=1, alpha=0.5)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        plt.tight_layout()
        return self._save(fig, "win_rate_rep.png")