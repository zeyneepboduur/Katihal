"""
Lityum-İyon Batarya Döngü (CCCV Deney) Simülasyonu
AKIŞ ŞEMASI:
[1. Kütüphane Yükleme] 
        ↓
[2. Deney Protokolü (3 Döngü: Deşarj -> Dinlenme -> CC-CV Şarj -> Dinlenme)] 
        ↓
[3. DFN Elektrokimyasal Model Tanımı] 
        ↓
[4. Simülasyon Yapılandırması (Model + Deney + CasADi Çözücü)] 
        ↓
[5. Sayısal Çözümleme] 
        ↓
[6. Terminal Voltaj Grafiği]
"""

import pybamm #PyBaMM pil modelleme kütüphanesini içeri aktarır

# 3 kez tekrarlanacak şarj/deşarj (CCCV) test protokolünü tanımlar
experiment = pybamm.Experiment(
    [
        "Discharge at C/10 for 10 hours",  # C/10 akımıyla 10 saat sabit deşarj
        "Rest for 1 hour",                 # 1 saat dinlenme (açık devre voltajı dengelenmesi)
        "Charge at 1 A until 4.1 V",       # 4.1 V'a ulaşana kadar 1 A sabit akımla şarj (CC aşaması)
        "Hold at 4.1 V until 50 mA",       # Akım 50 mA'e düşene kadar 4.1 V sabit voltajda tutma (CV aşaması)
        "Rest for 1 hour",                 # 1 saat dinlenme
    ]
    * 3                                    # Protokolü 3 tam çevrim boyunca tekrarlar
)

#Doyle-Fuller-Newman (DFN/P2D) elektrokimyasal pil modelini seçer
model = pybamm.lithium_ion.DFN()

#Modeli, deney protokolünü ve CasADi tabanlı diferansiyel denklem çözücüyü simülasyona bağlar
sim = pybamm.Simulation(
    model,
    experiment=experiment,
    solver=pybamm.CasadiSolver(),
)

#Tanımlanan tüm döngü protokolünü sayısal olarak çözer
sim.solve()

#Tüm çevrimler boyunca hücre uç gerilimini (voltaj) zamana bağlı grafik olarak çizer
sim.plot(["Terminal voltage [V]"])