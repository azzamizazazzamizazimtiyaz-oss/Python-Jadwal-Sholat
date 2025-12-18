import requests
from datetime import datetime, timedelta

def tampilkan_header():
    print("=" * 60)
    print("         🕌 APLIKASI JADWAL SHOLAT INDONESIA 🕌")
    print("=" * 60)
    print()

def ambil_jadwal_sholat(kota, negara="Indonesia", tanggal=None):
    try:
        base_url = "https://api.aladhan.com/v1/timingsByCity"

        params = {
            "city": kota,
            "country": negara,
            "method": 11  # Kemenag RI
        }

        if tanggal:
            params["date"] = tanggal

        print(f"\n⏳ Mengambil data untuk {kota}...")
        response = requests.get(base_url, params=params, timeout=10)

        if response.status_code == 200:
            data = response.json()
            if data["code"] == 200:
                return data["data"]
            else:
                print("❌ Data tidak ditemukan.")
        else:
            print(f"❌ Error HTTP {response.status_code}")

    except requests.exceptions.Timeout:
        print("❌ Koneksi timeout.")
    except requests.exceptions.ConnectionError:
        print("❌ Tidak ada koneksi internet.")
    except Exception as e:
        print(f"❌ Error: {e}")

    return None

def tampilkan_jadwal(data):
    if not data:
        return

    timings = data["timings"]
    date_info = data["date"]

    print("\n" + "=" * 60)
    print(f"📅 Tanggal: {date_info['readable']}")
    print(
        f"📅 Hijriah: {date_info['hijri']['day']} "
        f"{date_info['hijri']['month']['en']} {date_info['hijri']['year']}"
    )
    print("=" * 60)

    print(f"\n{'WAKTU SHOLAT':<20} {'JAM':<10}")
    print("-" * 32)

    waktu_sholat = {
        "Fajr": "Subuh",
        "Dhuhr": "Dzuhur",
        "Asr": "Ashar",
        "Maghrib": "Maghrib",
        "Isha": "Isya"
    }

    for api, nama in waktu_sholat.items():
        jam = timings[api].split(" ")[0]
        print(f"🕌 {nama:<17} {jam}")

    print("-" * 32)
    print(f"ℹ️  Imsak    : {timings['Imsak'].split(' ')[0]}")
    print(f"🌅 Sunrise : {timings['Sunrise'].split(' ')[0]}")
    print(f"🌙 Midnight: {timings['Midnight'].split(' ')[0]}")

def cari_waktu_terdekat(data):
    if not data:
        return

    now = datetime.now()
    timings = data["timings"]

    waktu_sholat = {
        "Subuh": timings["Fajr"],
        "Dzuhur": timings["Dhuhr"],
        "Ashar": timings["Asr"],
        "Maghrib": timings["Maghrib"],
        "Isya": timings["Isha"]
    }

    terdekat = None
    selisih_min = None

    for nama, waktu in waktu_sholat.items():
        jam, menit = map(int, waktu.split(" ")[0].split(":"))
        waktu_obj = now.replace(hour=jam, minute=menit, second=0)

        selisih = (waktu_obj - now).total_seconds()

        if selisih > 0 and (selisih_min is None or selisih < selisih_min):
            selisih_min = selisih
            terdekat = (nama, waktu)

    print("\n" + "=" * 60)
    print("⏰ WAKTU SHOLAT TERDEKAT")
    print("=" * 60)

    if terdekat:
        jam_sisa = int(selisih_min // 3600)
        menit_sisa = int((selisih_min % 3600) // 60)
        print(f"🕌 {terdekat[0]} - {terdekat[1].split(' ')[0]}")
        print(f"⏱️  Sisa waktu: {jam_sisa} jam {menit_sisa} menit")
    else:
        print("✅ Semua waktu sholat hari ini sudah lewat.")
        print("   Waktu berikutnya: Subuh besok")

def tampilkan_menu():
    print("\n" + "=" * 60)
    print("MENU:")
    print("1. Jadwal sholat hari ini")
    print("2. Jadwal sholat besok")
    print("3. Jadwal sholat tanggal tertentu")
    print("4. Cari waktu sholat terdekat")
    print("5. Ganti kota")
    print("6. Keluar")
    print("=" * 60)

def main():
    tampilkan_header()

    kota = input("🏙  Masukkan nama kota: ").strip()
    if not kota:
        print("❌ Kota tidak boleh kosong!")
        return

    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-6): ").strip()

        if pilihan == "1":
            tampilkan_jadwal(ambil_jadwal_sholat(kota))

        elif pilihan == "2":
            besok = (datetime.now() + timedelta(days=1)).strftime("%d-%m-%Y")
            tampilkan_jadwal(ambil_jadwal_sholat(kota, tanggal=besok))

        elif pilihan == "3":
            tanggal = input("Tanggal (DD-MM-YYYY): ").strip()
            tampilkan_jadwal(ambil_jadwal_sholat(kota, tanggal=tanggal))

        elif pilihan == "4":
            cari_waktu_terdekat(ambil_jadwal_sholat(kota))

        elif pilihan == "5":
            kota = input("🏙  Kota baru: ").strip() or kota

        elif pilihan == "6":
            print("\nTerima kasih! Jangan lupa sholat tepat waktu 🕌")
            break

        else:
            print("❌ Pilihan tidak valid.")

        input("\nTekan ENTER untuk lanjut...")

# ENTRY POINT YANG BENAR
if __name__ == "__main__":
    main()
