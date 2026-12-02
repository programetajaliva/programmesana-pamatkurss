"""

Autors: Līva Kārkliņa
Datums: 02.12.2026
Spēles mērķis: Savākt visus punktus un izvairīties no šķēršļiem, lai sasniegtu nākamo līmeni.

"""
vards = input("Ievadi varoņa vārdu: ")
speks = int(input("Uzbrukuma spēks: "))
veiksme = float(input("Veiksmes koeficients: "))

# Aprēķina dueļa punktus, kāpinot spēku kvadrātā, reizinot ar veiksmi un dalot ar 2 (veselā daļa)
rezultats = (speks ** 2) * veiksme // 2

print(f"{vards} duelī iegūst: {rezultats:.1f} punktus!")
