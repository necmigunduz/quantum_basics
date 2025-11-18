# Qiskit Kurulumu (terminal'de çalıştır):
# pip install qiskit qiskit-aer

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator
import matplotlib.pyplot as plt

# ============================================
# ÖRNEK 1: Basit Devre - Qubit Ölçümü
# ============================================
print("=" * 50)
print("ÖRNEK 1: Basit Devre")
print("=" * 50)

# 1 qubit ve 1 klasik bit oluştur
qr = QuantumRegister(1, 'q')  # 1 qubit
cr = ClassicalRegister(1, 'c')  # 1 klasik bit (ölçüm sonucu)
circuit1 = QuantumCircuit(qr, cr)

# Qubit'i ölç (ölçüm yapılır ve klasik bite yazılır)
circuit1.measure(qr[0], cr[0])

# Devreyi göster
print(circuit1)

# Devreyi çalıştır
simulator = AerSimulator()
job = simulator.run(circuit1, shots=1000)  # 1000 kez çalıştır
result = job.result()
counts = result.get_counts()

print(f"\nSonuçlar (1000 ölçüm):")
print(counts)
print("Açıklama: Qubit başlangıçta |0⟩ durumundadır, her zaman 0 ölçülür.\n")

# ============================================
# ÖRNEK 2: Hadamard Kapısı (Süperpozisyon)
# ============================================
print("=" * 50)
print("ÖRNEK 2: Hadamard Kapısı - Süperpozisyon")
print("=" * 50)

qr = QuantumRegister(1, 'q')
cr = ClassicalRegister(1, 'c')
circuit2 = QuantumCircuit(qr, cr)

# Hadamard kapısı uygula (süperpozisyon oluştur)
circuit2.h(qr[0])  # h = Hadamard

# Ölç
circuit2.measure(qr[0], cr[0])

print(circuit2)

job = simulator.run(circuit2, shots=1000)
result = job.result()
counts = result.get_counts()

print(f"\nSonuçlar (1000 ölçüm):")
print(counts)
print("Açıklama: Hadamard kapısı süperpozisyon oluşturur. 50% 0, 50% 1 beklenir.\n")

# ============================================
# ÖRNEK 3: Pauli-X Kapısı (NOT)
# ============================================
print("=" * 50)
print("ÖRNEK 3: Pauli-X Kapısı (NOT)")
print("=" * 50)

qr = QuantumRegister(1, 'q')
cr = ClassicalRegister(1, 'c')
circuit3 = QuantumCircuit(qr, cr)

# Pauli-X kapısı uygula (0 → 1 çevirme)
circuit3.x(qr[0])  # x = Pauli-X

# Ölç
circuit3.measure(qr[0], cr[0])

print(circuit3)

job = simulator.run(circuit3, shots=1000)
result = job.result()
counts = result.get_counts()

print(f"\nSonuçlar (1000 ölçüm):")
print(counts)
print("Açıklama: Pauli-X, qubit'i çevirir. |0⟩ → |1⟩, her zaman 1 ölçülür.\n")

# ============================================
# ÖRNEK 4: Hadamard + Pauli-X
# ============================================
print("=" * 50)
print("ÖRNEK 4: Hadamard + Pauli-X Kombinasyonu")
print("=" * 50)

qr = QuantumRegister(1, 'q')
cr = ClassicalRegister(1, 'c')
circuit4 = QuantumCircuit(qr, cr)

# İlk olarak Hadamard (süperpozisyon)
circuit4.h(qr[0])

# Sonra Pauli-X
circuit4.x(qr[0])

# Ölç
circuit4.measure(qr[0], cr[0])

print(circuit4)

job = simulator.run(circuit4, shots=1000)
result = job.result()
counts = result.get_counts()

print(f"\nSonuçlar (1000 ölçüm):")
print(counts)
print("Açıklama: H kapısı süperpozisyon oluşturur, X çevirir. 50% 0, 50% 1.\n")

# ============================================
# ÖRNEK 5: CNOT (Dolanıklık)
# ============================================
print("=" * 50)
print("ÖRNEK 5: CNOT Kapısı - Dolanıklık")
print("=" * 50)

qr = QuantumRegister(2, 'q')  # 2 qubit
cr = ClassicalRegister(2, 'c')  # 2 klasik bit
circuit5 = QuantumCircuit(qr, cr)

# İlk qubit'e Hadamard (süperpozisyon)
circuit5.h(qr[0])

# CNOT: Eğer 1. qubit 1 ise, 2. qubit'i çevir
circuit5.cx(qr[0], qr[1])  # cx = CNOT

# Her iki qubit'i ölç
circuit5.measure(qr, cr)

print(circuit5)

job = simulator.run(circuit5, shots=1000)
result = job.result()
counts = result.get_counts()

print(f"\nSonuçlar (1000 ölçüm):")
print(counts)
print("Açıklama: CNOT dolanıklık oluşturur.")
print("Sonuçlar: 00 veya 11 (birbirinin aynısı). 01 veya 10 yok!\n")

# ============================================
# ÖRNEK 6: 3 Qubit Süperpozisyonu
# ============================================
print("=" * 50)
print("ÖRNEK 6: 3 Qubit Süperpozisyonu")
print("=" * 50)

qr = QuantumRegister(3, 'q')
cr = ClassicalRegister(3, 'c')
circuit6 = QuantumCircuit(qr, cr)

# Üç qubit'e de Hadamard
circuit6.h(qr[0])
circuit6.h(qr[1])
circuit6.h(qr[2])

# Hepsini ölç
circuit6.measure(qr, cr)

print(circuit6)

job = simulator.run(circuit6, shots=1000)
result = job.result()
counts = result.get_counts()

print(f"\nSonuçlar (1000 ölçüm):")
for outcome, count in sorted(counts.items()):
    print(f"  {outcome}: {count}")
print("Açıklama: 3 qubit, 8 olası kombinasyon. Hepsi (000-111) eşit ihtimalle görünmelidir.\n")

print("=" * 50)
print("Tebrikler! İlk kuantum devrelerini yazdın! 🎉")
print("=" * 50)