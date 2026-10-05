import os
import pandas as pd
import geopandas as gpd
import matplotlib
matplotlib.use('QtAgg')
import matplotlib.pyplot as plt
from Functions.utils import getReferenceHeight

os.chdir(os.path.dirname(os.path.abspath(__file__)))

# 1. Analoge højder og de sande koordinater (de står i samme fil)
# Filen starter med en titellinje og en 'sep='-linje, og linjeskiftene er dobbelte,
# så pandas tæller 4 linjer, inden overskrifterne kommer. Derfor skiprows=4.
df_an = pd.read_csv('Data/GPS_Waypoints/Analog_punkter.csv', sep=';', skiprows=4)

# 2. DTM-højden i de sande koordinater
# getReferenceHeight kræver en GeoDataFrame, så vi laver punkterne (lon/lat i grader) om til en
punkter = gpd.GeoDataFrame(df_an,
                           geometry=gpd.points_from_xy(df_an['Longitude'], df_an['Latitude']),
                           crs='EPSG:4326')
punkter = getReferenceHeight(punkter)    # slår terrænhøjden op i kortet og omregner til meter (UTM)
dtm = punkter['Altitude_Reference_Terrain']

# 3. GPS-højder: for hvert sandt punkt finder vi det GPS-punkt, der ligger tættest på
df_gps = pd.read_csv('Results/test_GPS_points_with_reference_heights.csv')

gps = []        # højden i det nærmeste GPS-punkt, ét tal pr. sandt punkt
afstande = []   # hvor langt væk det nærmeste GPS-punkt lå [m]
for x, y in zip(punkter.geometry.x, punkter.geometry.y):
    # Pythagoras: afstanden fra det sande punkt til ALLE GPS-punkter (i filen er Longitude/Latitude UTM-meter)
    afstand = ((df_gps['Longitude'] - x)**2 + (df_gps['Latitude'] - y)**2) ** 0.5
    gps.append(df_gps['Altitude_MSL'][afstand.idxmin()])   # idxmin = rækken med den mindste afstand
    afstande.append(afstand.min())

# Tjek: afstandene skal være få meter. Er de store, ligger der ikke noget GPS-punkt tæt på
print(pd.Series(afstande).round(1))

# 4. Plot
nr = range(len(df_an))       # 0, 1, 2, ... = Pt0, Pt1, Pt2, ...

fig, ax1 = plt.subplots(1, 1, figsize=(10, 7))

ax1.plot(nr, dtm, 's-', label='DTM (idealplacering)')
ax1.plot(nr, df_an['Altitude'], 'o-', label='Analog')
ax1.plot(nr, gps, '^-', label='GPS (nærmeste punkt)')

ax1.set_ylabel('Højde (m)')
ax1.set_xlabel('Waypointnummer')
ax1.set_title('Højdemålinger langs idealplaceringen')
ax1.legend()
ax1.grid(True)

plt.show()