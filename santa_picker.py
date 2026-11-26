# %%
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

kids_excluded = {'Ellie': ['Mack', 'Jonathan'],
                'Mack': ['Ellie', 'Jonathan'],
                'Jonathan': ['Mack', 'Ellie'],
                'Benjamin': ['Mollie'],
                'Mollie': ['Benjamin'],
                'Henry': ['Nathaniel'],
                'Nathaniel': ['Henry'],
                'Jude': [],
                'Marilyn': []
                }

all_kids = list(kids_excluded.keys())

iterations = 100000

rng = np.random.default_rng()
all_give_tos = pd.DataFrame(columns=all_kids)
for it in range(iterations):
     give_to = rng.permutation(all_kids)
     if np.any(give_to == all_kids): # cannot give to self
          continue
     
     give_dict = dict(zip(all_kids, give_to))

     if np.any([give_dict[kid] in kids_excluded[kid] for kid in all_kids]): # cannot give to excluded
          continue
     
     all_give_tos.loc[len(all_give_tos)] = give_to

summary_counts = all_give_tos.apply(lambda col: col.value_counts()).fillna(0).astype(int)
summary_counts = summary_counts.loc[all_kids] # reorder to square
summary_frac = summary_counts / summary_counts.sum()

fh, ax = plt.subplots(figsize=(4, 4))
sns.heatmap(summary_frac,
            vmin=0,
            cmap='Reds',
            cbar_kws={'label': 'Prob.'},
            ax=ax)

# %% Choose

pull_ind = rng.choice(range(len(all_give_tos)))
this_choice = all_give_tos.loc[pull_ind]

for giver in this_choice:
     print(f'{giver} gives to {this_choice[giver]}')

# %%
