# %%
import numpy as np
import pandas as pd

sibs = [['Ellie', 'Mack', 'Jonathan'],
        ['Benjamin', 'Mollie'],
        ['Henry', 'Nathaniel'],
        ['Jude'],
        ['Marilyn']]

remaining_receivers = np.concat(sibs)

givers = []
receivers = []

for sib_set in sibs:
    for giver in sib_set:
        allowable_receivers = remaining_receivers[~np.isin(remaining_receivers, sib_set)]
        new_receiver = np.random.choice(allowable_receivers)
        givers.append(giver)
        receivers.append(new_receiver)
        remaining_receivers = np.delete(remaining_receivers, np.where(remaining_receivers==new_receiver)[0])

sort_ind = np.argsort(givers)

secret_santas = pd.DataFrame()
secret_santas['givers'] = np.array(givers)[sort_ind]
secret_santas['receivers'] = np.array(receivers)[sort_ind]

print(secret_santas)
# %%
