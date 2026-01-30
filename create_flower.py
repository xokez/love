import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Ellipse
import matplotlib.patches as mpatches

# Configurar figura con fondo transparente
fig, ax = plt.subplots(1, 1, figsize=(8, 10), facecolor='none')
ax.set_xlim(-2, 2)
ax.set_ylim(-1, 4)
ax.axis('off')
ax.set_aspect('equal')

# Colores suaves
rosa_suave = '#e8c4c9'
rosa_claro = '#f5e6e8'
dorado = '#c9a961'
marron = '#8b6f47'
verde_tallo = '#a4b494'
verde_hoja = '#8fa380'

# Tallo
tallo_x = [0, 0.02, 0.03, 0.02, 0, -0.01]
tallo_y = [0, 0.8, 1.6, 2.3, 3.0, 3.5]
ax.plot(tallo_x, tallo_y, color=verde_tallo, linewidth=4, zorder=1)

# Hojas - más orgánicas y elegantes
# Hoja izquierda
hoja_izq = mpatches.FancyBboxPatch(
    (-0.6, 1.2), 0.5, 0.7,
    boxstyle="round,pad=0.1",
    transform=ax.transData,
    facecolor=verde_hoja,
    edgecolor=verde_tallo,
    linewidth=1.5,
    alpha=0.85,
    zorder=0
)
ax.add_patch(hoja_izq)

# Hoja derecha
hoja_der = mpatches.FancyBboxPatch(
    (0.1, 1.8), 0.5, 0.6,
    boxstyle="round,pad=0.1",
    transform=ax.transData,
    facecolor=verde_hoja,
    edgecolor=verde_tallo,
    linewidth=1.5,
    alpha=0.85,
    zorder=0
)
ax.add_patch(hoja_der)

# Pétalos - 8 pétalos en forma de rosa
num_petalos = 8
radio_petalo = 0.55
centro_flor = (0, 3.5)

for i in range(num_petalos):
    angulo = 2 * np.pi * i / num_petalos
    x_offset = 0.4 * np.cos(angulo)
    y_offset = 0.4 * np.sin(angulo)
    
    # Pétalos externos
    petalo = Ellipse(
        (centro_flor[0] + x_offset, centro_flor[1] + y_offset),
        width=radio_petalo,
        height=radio_petalo * 1.3,
        angle=np.degrees(angulo),
        facecolor=rosa_suave,
        edgecolor=rosa_claro,
        linewidth=2,
        alpha=0.9,
        zorder=2
    )
    ax.add_patch(petalo)

# Capa de pétalos internos más pequeños
for i in range(num_petalos):
    angulo = 2 * np.pi * i / num_petalos + np.pi / num_petalos
    x_offset = 0.2 * np.cos(angulo)
    y_offset = 0.2 * np.sin(angulo)
    
    petalo_interno = Ellipse(
        (centro_flor[0] + x_offset, centro_flor[1] + y_offset),
        width=radio_petalo * 0.6,
        height=radio_petalo * 0.8,
        angle=np.degrees(angulo),
        facecolor=rosa_claro,
        edgecolor=rosa_suave,
        linewidth=1.5,
        alpha=0.95,
        zorder=3
    )
    ax.add_patch(petalo_interno)

# Centro de la flor
centro = Circle(centro_flor, 0.18, facecolor=dorado, edgecolor=marron, linewidth=2, zorder=4)
ax.add_patch(centro)

# Detalles del centro con puntos pequeños
for i in range(12):
    angulo = 2 * np.pi * i / 12
    x = centro_flor[0] + 0.1 * np.cos(angulo)
    y = centro_flor[1] + 0.1 * np.sin(angulo)
    punto = Circle((x, y), 0.02, facecolor=marron, zorder=5, alpha=0.7)
    ax.add_patch(punto)

# Guardar con fondo transparente
plt.savefig('/home/claude/flower.png', 
            dpi=300, 
            bbox_inches='tight', 
            transparent=True,
            facecolor='none',
            edgecolor='none',
            pad_inches=0.1)

print("Flor creada exitosamente: flower.png")
