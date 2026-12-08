
import subprocess
import platform

def cek_koneksi(host):
    sistem = platform.system()

    if sistem == "Windows":
        perintah = ["ping", "-n", "4", host]
    else:
        perintah = ["ping", "-c", "4", host]

    hasil = subprocess.run(
        perintah,
        capture_output=True,
        text=True
    )

    print("\n===== HASIL CEK JARINGAN =====")

    if hasil.returncode == 0:
        print("Status: TERHUBUNG")
    else:
        print("Status: TIDAK TERHUBUNG")

    print(hasil.stdout)

print("==============================")
print("   TKJ NETWORK DIAGNOSTIC")
print("==============================")

target = input("Masukkan alamat tujuan: ")
cek_koneksi(target)
