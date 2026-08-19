import matplotlib.pyplot as plt  # 2D ve 3D grafik çizimi ve görselleştirme için
import numpy as np  # Matris işlemleri, açılar ve koordinat hesaplamaları için


atom = {
    'element': 'S',                        # Kimyasal sembolü (Kükürt)
    'pos': np.array([0.0, 0.0, 0.0]),      # 3D Kartezyen uzaydaki merkez konumu (x=0, y=0, z=0)
    'radius': 1.80,                        # Van der Waals yarıçapı (Ångström - Å cinsinden)
    'color': 'gold'                        # CPK standart renk kodu (Kükürt sarı/altın rengindedir)
}


fig = plt.figure(figsize=(7, 7))           # 7x7 inç boyutunda boş çizim penceresi açar
ax = fig.add_subplot(111, projection='3d') # Pencerenin içine 3 boyutlu koordinat eksenlerini ekler


# Küresel koordinatlardaki açı dizileri:
u = np.linspace(0, 2 * np.pi, 50)          # 0 - 360 derece arası yatay tarama açısı (boylam, 50 adım)
v = np.linspace(0, np.pi, 50)              # 0 - 180 derece arası düşey tarama açısı (enlem, 50 adım)

# Küresel koordinatlardan Kartezyen (x, y, z) koordinatlarına geçiş ve merkeze öteleme:
x = atom['radius'] * np.outer(np.cos(u), np.sin(v)) + atom['pos'][0]  # x = r * cos(u) * sin(v) + x0
y = atom['radius'] * np.outer(np.sin(u), np.sin(v)) + atom['pos'][1]  # y = r * sin(u) * sin(v) + y0
z = atom['radius'] * np.outer(np.ones(np.size(u)), np.cos(v)) + atom['pos'][2]  # z = r * cos(v) + z0


# 3D küre yüzeyini ekrana basar:
ax.plot_surface(
    x, y, z,
    color=atom['color'],                   # Atomun rengi (sarı)
    alpha=0.9,                             # Yüzeyin opaklığı (%90 opak, hafif saydam)
    edgecolor='darkgoldenrod',             # Yüzey kafes çizgilerinin rengi (derinlik hissi için)
    linewidth=0.2                          # Kafes çizgilerinin kalınlığı
)

# Eksen oranlarını 1:1:1 yapar (kürenin elips gibi basık görünmesini engeller):
ax.set_box_aspect([1, 1, 1])

# Görüş alanının sınırlarını belirler (merkeze göre -3 Å ile +3 Å arası):
ax.set_xlim([-3, 3])
ax.set_ylim([-3, 3])
ax.set_zlim([-3, 3])

# Başlık ve eksen etiketleri:
ax.set_title("Kükürt Atomu ($S$)", fontsize=14, fontweight='bold')
ax.set_xlabel("X (Å)")
ax.set_ylabel("Y (Å)")
ax.set_zlabel("Z (Å)")

# Grafiği interaktif pencerede gösterir:
plt.show()