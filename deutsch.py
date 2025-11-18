# Deutsch Algoritması
# Sorumuz: "f(0) XOR f(1) = 0 mı yoksa 1 mi?"
# Klasik: 2 sorgu gerekir. Kuantum: 1 sorgu!

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator

# ============================================
# DEUTSCH ALGORITMASINI ANLAMAK
# ============================================

print("=" * 60)
print("DEUTSCH ALGORITMASININ TEMELLERI")
print("=" * 60)

print("""
Problemimiz:
  f, bir fonksiyon olsun. Input: 0 veya 1. Output: 0 veya 1.
  
  4 olası f vardır:
  1. f(0)=0, f(1)=0  → "Constant" (sabit)
  2. f(0)=0, f(1)=1  → "Balanced" (dengeli)
  3. f(0)=1, f(1)=0  → "Balanced" (dengeli)
  4. f(0)=1, f(1)=1  → "Constant" (sabit)

Soru: f "Constant" mı, yoksa "Balanced" mı?

Klasik çözüm: f(0) ve f(1)'i hesapla → 2 sorgu
Kuantum çözüm: 1 sorgu ile cevap ver! (Deutsch Algoritması)
""")

print("=" * 60)
print("DEUTSCH ALGORITMASININ ADIMLARI")
print("=" * 60)

print("""
1. 2 qubit oluştur: |q0⟩ = |0⟩, |q1⟩ = |1⟩
2. Her ikisine Hadamard uygula → süperpozisyon
3. Oracle (f fonksiyonunu uygula)
4. İlk qubite Hadamard uygula
5. İlk qubit'i ölç:
   - Sonuç 0 ise: f CONSTANT
   - Sonuç 1 ise: f BALANCED
""")

# ============================================
# ÖRNEK 1: f(x) = 0 (Constant - ID kapısı yok)
# ============================================
print("\n" + "=" * 60)
print("ÖRNEK 1: f(x) = 0 (Constant)")
print("=" * 60)

def deutsch_constant_zero():
    qr = QuantumRegister(2, 'q')
    cr = ClassicalRegister(1, 'c')
    circuit = QuantumCircuit(qr, cr)
    
    # Step 1: Initialize
    circuit.x(qr[1])  # |q1⟩ = |1⟩
    
    # Step 2: Hadamard
    circuit.h(qr[0])
    circuit.h(qr[1])
    
    # Step 3: Oracle (f(x) = 0 demek: hiçbir şey yapma!)
    # (Identity - no operation)
    
    # Step 4: Hadamard
    circuit.h(qr[0])
    
    # Step 5: Ölç
    circuit.measure(qr[0], cr[0])
    
    return circuit

circuit1 = deutsch_constant_zero()
print(circuit1)

simulator = AerSimulator()
job = simulator.run(circuit1, shots=1000)
result = job.result()
counts = result.get_counts()

print(f"\nSonuçlar: {counts}")
print("→ 0 ise CONSTANT, 1 ise BALANCED")
print("Beklenen: 0 (Constant)")

# ============================================
# ÖRNEK 2: f(x) = 1 (Constant)
# ============================================
print("\n" + "=" * 60)
print("ÖRNEK 2: f(x) = 1 (Constant)")
print("=" * 60)

def deutsch_constant_one():
    qr = QuantumRegister(2, 'q')
    cr = ClassicalRegister(1, 'c')
    circuit = QuantumCircuit(qr, cr)
    
    # Step 1: Initialize
    circuit.x(qr[1])  # |q1⟩ = |1⟩
    
    # Step 2: Hadamard
    circuit.h(qr[0])
    circuit.h(qr[1])
    
    # Step 3: Oracle (f(x) = 1 demek: q1'i her zaman çevir!)
    circuit.x(qr[1])  # Pauli-X
    
    # Step 4: Hadamard
    circuit.h(qr[0])
    
    # Step 5: Ölç
    circuit.measure(qr[0], cr[0])
    
    return circuit

circuit2 = deutsch_constant_one()
print(circuit2)

job = simulator.run(circuit2, shots=1000)
result = job.result()
counts = result.get_counts()

print(f"\nSonuçlar: {counts}")
print("→ 0 ise CONSTANT, 1 ise BALANCED")
print("Beklenen: 0 (Constant)")

# ============================================
# ÖRNEK 3: f(x) = x (Balanced - Identity)
# ============================================
print("\n" + "=" * 60)
print("ÖRNEK 3: f(x) = x (Balanced)")
print("=" * 60)

def deutsch_balanced_identity():
    qr = QuantumRegister(2, 'q')
    cr = ClassicalRegister(1, 'c')
    circuit = QuantumCircuit(qr, cr)
    
    # Step 1: Initialize
    circuit.x(qr[1])  # |q1⟩ = |1⟩
    
    # Step 2: Hadamard
    circuit.h(qr[0])
    circuit.h(qr[1])
    
    # Step 3: Oracle (f(x) = x demek: CNOT uygula)
    circuit.cx(qr[0], qr[1])
    
    # Step 4: Hadamard
    circuit.h(qr[0])
    
    # Step 5: Ölç
    circuit.measure(qr[0], cr[0])
    
    return circuit

circuit3 = deutsch_balanced_identity()
print(circuit3)

job = simulator.run(circuit3, shots=1000)
result = job.result()
counts = result.get_counts()

print(f"\nSonuçlar: {counts}")
print("→ 0 ise CONSTANT, 1 ise BALANCED")
print("Beklenen: 1 (Balanced)")

# ============================================
# ÖRNEK 4: f(x) = NOT x (Balanced)
# ============================================
print("\n" + "=" * 60)
print("ÖRNEK 4: f(x) = NOT x (Balanced)")
print("=" * 60)

def deutsch_balanced_not():
    qr = QuantumRegister(2, 'q')
    cr = ClassicalRegister(1, 'c')
    circuit = QuantumCircuit(qr, cr)
    
    # Step 1: Initialize
    circuit.x(qr[1])  # |q1⟩ = |1⟩
    
    # Step 2: Hadamard
    circuit.h(qr[0])
    circuit.h(qr[1])
    
    # Step 3: Oracle (f(x) = NOT x demek: X sonra CNOT)
    circuit.x(qr[0])
    circuit.cx(qr[0], qr[1])
    circuit.x(qr[0])
    
    # Step 4: Hadamard
    circuit.h(qr[0])
    
    # Step 5: Ölç
    circuit.measure(qr[0], cr[0])
    
    return circuit

circuit4 = deutsch_balanced_not()
print(circuit4)

job = simulator.run(circuit4, shots=1000)
result = job.result()
counts = result.get_counts()

print(f"\nSonuçlar: {counts}")
print("→ 0 ise CONSTANT, 1 ise BALANCED")
print("Beklenen: 1 (Balanced)")

# ============================================
# ÖZETLEMESİ
# ============================================
print("\n" + "=" * 60)
print("ÖZET")
print("=" * 60)
print("""
Deutsch Algoritması:
✓ Örnek 1: f(x)=0 → Sonuç: 0 (Constant) ✓
✓ Örnek 2: f(x)=1 → Sonuç: 0 (Constant) ✓
✓ Örnek 3: f(x)=x → Sonuç: 1 (Balanced) ✓
✓ Örnek 4: f(x)=NOT x → Sonuç: 1 (Balanced) ✓

Kuantum Avantajı:
- Klasik: 2 sorgu (f(0) ve f(1) hesapla)
- Kuantum: 1 sorgu (oracle bir kez uygula)

İlk GERÇEK kuantum algoritmasını yazdın! 🎉
""")