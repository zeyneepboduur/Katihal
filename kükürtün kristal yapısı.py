import matplotlib.pyplot as plt  # 2D/3D bilimsel grafik ve veri görselleştirme kütüphanesi
import numpy as np  # Vektörel hesaplamalar, matrisler ve trigonometrik fonksiyonlar kütüphanesi


radius_ring = 2.15      # Taç halkasının merkezden atomlara olan yatay yarıçapı (Angstrom)
height_offset = 0.65    # Zikzak taç geometrisi için Z eksenindeki düşey dalgalanma payı (Å)

s8_coords = []          # 8 kükürt atomunun (x, y, z) koordinatlarını tutacak boş liste

for i in range(8):      # 0'dan 7'ye kadar 8 atom için döngü başlat
    angle = i * (2 * np.pi / 8)  # Çemberi 8 eşit parçaya bölerek her atoma 45 derecelik radyan açı 
    x = radius_ring * np.cos(angle)  # Açının kosinüsü ile atomun x koordinatını belirliyor
    y = radius_ring * np.sin(angle)  # Açının sinüsü ile atomun y koordinatını belirliyor
    
    # Taç yapısından dolayı atomlar yukarı (+z) aşağı (-z) olacak şekilde yerleştiriyoruz:
    z = height_offset if i % 2 == 0 else -height_offset  # Çift indisler yukarıda (+0.65), tekler aşağıda (-0.65)
    
    s8_coords.append([x, y, z])  # Hesaplanan (x, y, z) koordinat demetini listeye ekleyor

s8_coords = np.array(s8_coords)  # Koordinat listesini hızlı matematiksel işlem yapılabilen NumPy matrisine çeviriyor


# Alfa-kükürt kristali ortorombik sistemdedir: Eksen uzunlukları farklı (a != b != c), tüm açılar 90°
a = 10.46   # Kristal kafesin a ekseni uzunluğu (Å)
b = 12.87   # Kristal kafesin b ekseni uzunluğu (Å)
c = 24.49   # Kristal kafesin c ekseni uzunluğu (Å)

# Birim hücreyi 3 boyutta kutu gibi gösterecek 12 kenarın köşe koordinatları (X_baş-son, Y_baş-son, Z_baş-son):
lattice_box = [
    [[0, a], [0, 0], [0, 0]],    # Taban ön kenar (X boyunca)
    [[0, a], [b, b], [0, 0]],    # Taban arka kenar (X boyunca)
    [[0, a], [0, 0], [c, c]],    # Tavan ön kenar (X boyunca)
    [[0, a], [b, b], [c, c]],    # Tavan arka kenar (X boyunca)
    [[0, 0], [0, b], [0, 0]],    # Taban sol kenar (Y boyunca)
    [[a, a], [0, b], [0, 0]],    # Taban sağ kenar (Y boyunca)
    [[0, 0], [0, b], [c, c]],    # Tavan sol kenar (Y boyunca)
    [[a, a], [0, b], [c, c]],    # Tavan sağ kenar (Y boyunca)
    [[0, 0], [0, 0], [0, c]],    # Sol-ön düşey kenar (Z boyunca)
    [[a, a], [0, 0], [0, c]],    # Sağ-ön düşey kenar (Z boyunca)
    [[0, 0], [b, b], [0, c]],    # Sol-arka düşey kenar (Z boyunca)
    [[a, a], [b, b], [0, c]],    # Sağ-arka düşey kenar (Z boyunca)
]

# Birim hücre içine yerleşmesi gereken S8 moleküllerinin merkez koordinatları:
unit_cell_centers = [
    np.array([a * 0.25, b * 0.25, c * 0.25]),  # Birinci S8 molekülünün hücre içindeki konumu
    np.array([a * 0.75, b * 0.75, c * 0.75])   # İkinci S8 molekülünün hücre içindeki konumu
]


fig = plt.figure(figsize=(9, 8))            # 9x8 inç boyutunda boş çizim penceresini tanımlıyor
ax = fig.add_subplot(111, projection='3d')  # Sahneyi 3 boyutlu çizim eksenlerini dönüştürüyor

# Her bir kükürt atomunu 3D de katı bir küre şeklinde çizen fonksiyon da bu:
def draw_sphere(ax, center, radius=0.6, color='gold'):
    u = np.linspace(0, 2 * np.pi, 20)       # Kürenin çevresi için 0-360 derece arası yatay açı dizisi
    v = np.linspace(0, np.pi, 20)           # Kürenin kutupları için 0-180 derece arası düşey açı dizisi
    
    # Küresel koordinat denklemleriyle yüzey koordinatlarını bulup merkez noktasına ötelyor:
    xs = radius * np.outer(np.cos(u), np.sin(v)) + center[0]  # Küre yüzeyinin X noktaları
    ys = radius * np.outer(np.sin(u), np.sin(v)) + center[1]  # Küre yüzeyinin Y noktaları
    zs = radius * np.outer(np.ones(np.size(u)), np.cos(v)) + center[2]  # Küre yüzeyinin Z noktaları
    
    # Küre yüzeyini ekrana basmak için bunlar da:
    ax.plot_surface(
        xs, ys, zs,
        color=color,                        # Atomun rengi (sarı)
        alpha=0.9,                          # Yüzey saydamlığı (%90 opak)
        edgecolor='goldenrod',              # Derinlik kazandıran ağ çizgisi rengi
        linewidth=0.1                       # Ağ çizgilerinin inceliği
    )



# Hücre içindeki her bir S8 molekülü merkezi için döngü çalıştırılıyor:
for center in unit_cell_centers:
    mol_coords = s8_coords + center         # S8 halkasının tüm atomlarını hedef merkeze öteler
    
    # 8 atomu sırayla küre olarak çizdiriyor:
    for atom_pos in mol_coords:
        draw_sphere(ax, atom_pos, radius=0.6, color='gold')
    
    # Kovalent S-S bağlarını halkayı tamamlayacak şekilde çizdiriyor:
    for i in range(8):
        next_i = (i + 1) % 8                # 7. atomu 0. atoma bağlamak için modüler aritmetik (halka)
        ax.plot(
            [mol_coords[i, 0], mol_coords[next_i, 0]],      # Başlangıç ve bitiş atomlarının X koordinatları
            [mol_coords[i, 1], mol_coords[next_i, 1]],      # Başlangıç ve bitiş atomlarının Y koordinatları
            [mol_coords[i, 2], mol_coords[next_i, 2]],      # Başlangıç ve bitiş atomlarının Z koordinatları
            color='darkgoldenrod',                          # Kimyasal bağ çizgisinin rengi
            linewidth=2.5                                   # Bağ çizgisinin kalınlığı
        )

# Birim hücrenin ortorombik kafes sınır çizgilerini (12 kenar) kesikli çizgiyle çizmek için :
for line in lattice_box:
    ax.plot(line[0], line[1], line[2], color='gray', linestyle='--', linewidth=1)


ax.set_box_aspect([a, b, c])                # Eksen oranlarını kafes sabitlerine (a, b, c) göre ölçekle
ax.set_xlim([0, a])                         # X ekseni sınırını 0 ile a (10.46 Å) arasına sabitle
ax.set_ylim([0, b])                         # Y ekseni sınırını 0 ile b (12.87 Å) arasına sabitle
ax.set_zlim([0, c])                         # Z ekseni sınırını 0 ile c (24.49 Å) arasına sabitle

ax.set_title(r"$\alpha$-Kükürt Ortorombik Kristal Birim Hücresi ($S_8$)", fontsize=13, fontweight='bold')  # Grafiğinbaşlığı
ax.set_xlabel("a (Å)")                      # X ekseni kafes etiketi
ax.set_ylabel("b (Å)")                      # Y ekseni kafes etiketi
ax.set_zlabel("c (Å)")                      # Z ekseni kafes etiketi

plt.show()                                  # Hazırlanan 3D kristal modelini ekranda açıyoruz
