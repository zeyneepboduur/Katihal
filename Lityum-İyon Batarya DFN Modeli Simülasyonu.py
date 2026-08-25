"""
Lityum-İyon Batarya DFN Modeli Simülasyonu
AKIŞ ŞEMASI:
[1. Modül Çağrısı] -> [2. DFN Model Seçimi] ->
 [3. Simülasyon Kurulumu] -> [4. 1 Saatlik Çözüm] -> 
 [5. Voltaj Grafiği]
"""



import pybamm # PyBaMM pil simülasyon kütüphanesini içeri aktarır
model = pybamm.lithium_ion.DFN()# Doyle-Fuller-Newman (DFN/P2D) elektrokimyasal pil modelini seçer
sim = pybamm.Simulation(model)# Modeli parametreler ve sayısal çözücü ile simülasyona hazırlar
sim.solve([0, 3600])# Modeli 0-3600 saniye (1 saat) aralığında deşarj için çözer
sim.plot(["Terminal voltage [V]"])# Zamana bağlı terminal gerilimini (voltaj) grafik olarak çizer
