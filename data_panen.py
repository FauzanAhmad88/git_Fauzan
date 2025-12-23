data_panen = {
    'lokasi1': {
        'nama_lokasi': 'Kebun A',
        'hasil_panen': {
            'padi': 1200,
            'jagung': 800,
            'kedelai': 500
        }
    },
    'lokasi2': {
        'nama_lokasi': 'Kebun B',
        'hasil_panen': {
            'padi': 1500,
            'jagung': 900,
            'kedelai': 450
        }
    },
    'lokasi3': {
        'nama_lokasi': 'Kebun C',
        'hasil_panen': {
            'padi': 1100,
            'jagung': 750,
            'kedelai': 600
        }
    },
    'lokasi4': {
        'nama_lokasi': 'Kebun D',
        'hasil_panen': {
            'padi': 1300,
            'jagung': 850,
            'kedelai': 550
        }
    },
    'lokasi5': {
        'nama_lokasi': 'Kebun E',
        'hasil_panen': {
            'padi': 1400,
            'jagung': 950,
            'kedelai': 480
        }
    }
}
# variabel 1
print("perintah 1")
for l in data_panen.values():
    print(l['nama_lokasi'], l['hasil_panen'])
    
# varibel 2
print("perintah 2")
print("hasil panen jagung dari lokasi 2: ", data_panen['lokasi2']['hasil_panen']['jagung'])
# variabel ke 3
print("perintah 3")
print("nama lokasi dari lokasi3:",data_panen['lokasi3']['nama_lokasi'])

#variabel ke 4
print("perintah 4")
padi = {k: v['hasil_panen']['padi'] for k, v in data_panen.items()}
kedelai = {k: v['hasil_panen']['kedelai'] for k, v in data_panen.items()}
print(padi)
print(kedelai)

#variabel ke 5
print("perintah 5")
padi1, kedelai1 = data_panen['lokasi1']['hasil_panen']['padi'], data_panen['lokasi1']['hasil_panen']['kedelai']
padi2, kedelai2 = data_panen['lokasi2']['hasil_panen']['padi'], data_panen['lokasi2']['hasil_panen']['kedelai']
padi3, kedelai3 = data_panen['lokasi3']['hasil_panen']['padi'], data_panen['lokasi3']['hasil_panen']['kedelai']
padi4, kedelai4 = data_panen['lokasi4']['hasil_panen']['padi'], data_panen['lokasi4']['hasil_panen']['kedelai']
padi5, kedelai5 = data_panen['lokasi5']['hasil_panen']['padi'], data_panen['lokasi5']['hasil_panen']['kedelai']
print("padi 1", padi1, "kedelai 1", kedelai1)
print("padi 2", padi2, "kedelai 2", kedelai2)
print("padi 3", padi3, "kedelai 3", kedelai3)
print("padi 4", padi4, "kedelai 4", kedelai4)
print("padi 5", padi5, "kedelai 5", kedelai5)

#variabel ke 6
print("perintah ke 6")
for l in data_panen.values():
    print(l['nama_lokasi'], "PERLU PERHATIAN" if l['hasil_panen']['padi'] > 1300 or l['hasil_panen']['jagung'] > 800 else "kondisi baik")
#tugas gitgit loggit 