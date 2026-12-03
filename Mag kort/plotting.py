import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

df = pd.read_csv(r'Mag kort\microbit-data-2026-11-26T09-32-02-224Z.csv', sep='\t', skiprows=1)

tx, Bx = df.iloc[:, 0].to_numpy(), df.iloc[:, 1].to_numpy()
ty, By = df.iloc[:, 2].to_numpy(), df.iloc[:, 3].to_numpy()
tz, Bz = df.iloc[:, 4].to_numpy(), df.iloc[:, 5].to_numpy()

By_i = np.interp(tx, ty, By)
Bz_i = np.interp(tx, tz, Bz)

B_tot = np.sqrt(Bx**2 + By_i**2 + Bz_i**2)

plt.figure(figsize=(10, 5))
plt.plot(tx, B_tot, marker='o', markersize=3, linewidth=1, label='|B| (totalfelt)')
plt.xlabel('Tid (s)')
plt.ylabel('|B| (µT)')
plt.title('Totalfelt |B| = √(Bx² + By² + Bz²)')
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()