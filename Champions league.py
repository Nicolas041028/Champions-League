import numpy as np
import matplotlib.pyplot as plt


Teaminf = np.loadtxt('equiposChampions.csv', delimiter=',', dtype=str, skiprows=1)

Info = np.loadtxt('equiposChampions.csv', delimiter=',', dtype=str, max_rows=1)

Teams = Teaminf[:, 0]
Teamcountry = Teaminf[:, 1]
TeamMw = Teaminf[:, 2]
TeamMe = Teaminf[:, 3]
TeamMl = Teaminf[:, 4]
TeamGf = Teaminf[:, 5]
TeamGc = Teaminf[:, 6]

Colores = {
    'Real Madrid': '#DAA520',
    'Manchester City': '#0284C7',
    'Bayern Munich': '#8B0000',
    'Paris Saint-Germain': '#1E1B4B',
    'Inter Milan': '#000080',
    'Arsenal': '#FF0000',
    'Barcelona': '#800000',
    'Borussia Dortmund': '#FFFF00',
    'Liverpool': '#DC143C',
    'Atletico Madrid': '#808080',
    'Juventus': '#000000',
    'AC Milan': '#B22222',
    'Benfica': '#BDB76B',
    'Ajax': '#2F4F4F',
    'Napoli': '#38BDF8',
    'RB Leipzig': '#EA580C',
    'Porto': '#C0C0C0',
    'Tottenham': '#673AB7',
    'Chelsea': '#00FF00',
    'Sevilla': '#FF6347'
}



#print(Info)
#print(Teaminf)
#print(Teams)
#print(Teamcountry)
#print(TeamMw)
#print(TeamMe)
#print(TeamMl)
#print(TeamGf)
#print(TeamGc)

#print()

TeamGd = TeamGf.astype(int) - TeamGc.astype(int)
TeamMp = TeamMw.astype(int) * 3 + TeamMe.astype(int) * 1 + TeamMl.astype(int) * 0

TeamColors = [Colores[equipo] for equipo in Teams]

Orden = np.argsort(TeamMp)[::-1]

Teams = Teams[Orden]
TeamMp = TeamMp[Orden]
TeamColors = np.array(TeamColors)[Orden]

#print(TeamGd)
#print()
#print(TeamMp)

Tabla = np.column_stack((Teams, TeamMp, TeamGd))

np.savetxt('tabla_posiciones.csv', Tabla,
           delimiter=',', fmt='%s',
           header='Equipo,Puntos,Diferencia_Goles',
           comments='')

plt.figure(figsize=(14, 7))

Barras = plt.bar(Teams, TeamMp, color=TeamColors)

plt.bar_label(Barras, padding=3)

plt.yticks(range(0, max(TeamMp) + 5, 1))
plt.xticks(rotation=90)

plt.tight_layout()

plt.savefig('Equipos y Puntos Champions League.png')

plt.show()



