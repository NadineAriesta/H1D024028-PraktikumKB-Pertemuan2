# IMPORT LIBRARY
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# VARIABEL FUZZY
# Input
suhu = ctrl.Antecedent(np.arange(0, 41, 1), 'suhu')
kelembapan = ctrl.Antecedent(np.arange(0, 101, 1), 'kelembapan')

# Output
kecepatan = ctrl.Consequent(np.arange(0, 101, 1), 'kecepatan')

# HIMPUNAN FUZZY
# Suhu
suhu['dingin'] = fuzz.trimf(suhu.universe, [0, 10, 20])
suhu['normal'] = fuzz.trimf(suhu.universe, [15, 25, 35])
suhu['panas'] = fuzz.trimf(suhu.universe, [30, 35, 40])

# Kelembapan
kelembapan['kering'] = fuzz.trimf(kelembapan.universe, [0, 25, 50])
kelembapan['sedang'] = fuzz.trimf(kelembapan.universe, [30, 50, 70])
kelembapan['lembap'] = fuzz.trimf(kelembapan.universe, [60, 80, 100])

# Kecepatan kipas
kecepatan['lambat'] = fuzz.trimf(kecepatan.universe, [0, 25, 50])
kecepatan['sedang'] = fuzz.trimf(kecepatan.universe, [30, 50, 70])
kecepatan['cepat'] = fuzz.trimf(kecepatan.universe, [60, 80, 100])

rule1 = ctrl.Rule(suhu['dingin'] & kelembapan['kering'], kecepatan['lambat'])
rule2 = ctrl.Rule(suhu['dingin'] & kelembapan['lembap'], kecepatan['sedang'])
rule3 = ctrl.Rule(suhu['normal'] & kelembapan['kering'], kecepatan['sedang'])
rule4 = ctrl.Rule(suhu['normal'] & kelembapan['lembap'], kecepatan['cepat'])
rule5 = ctrl.Rule(suhu['panas'] & kelembapan['kering'], kecepatan['cepat'])
rule6 = ctrl.Rule(suhu['panas'] & kelembapan['lembap'], kecepatan['cepat'])

# SISTEM FUZZY
system_ctrl = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5, rule6])
system = ctrl.ControlSystemSimulation(system_ctrl)

suhu_input = 30
kelembapan_input = 70

system.input['suhu'] = suhu_input
system.input['kelembapan'] = kelembapan_input

system.compute()

print("=== HASIL SISTEM FUZZY KIPAS ANGIN ===")
print("Suhu        :", suhu_input, "°C")
print("Kelembapan  :", kelembapan_input, "%")
print("Kecepatan   :", round(system.output['kecepatan'], 2))

suhu.view()
kelembapan.view()
kecepatan.view(sim=system)

plt.show()