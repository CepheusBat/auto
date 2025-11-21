import os
import time 

def banner():
    print("""
===========================================
      CEPHEUS OTO INSTALLATION TOOL
===========================================
    """)

def kali_arac_kurulum():
    print("[*] Kali araçları yükleniyor...\n")
    time.sleep(5)
    kali_paketleri = [
        "nmap", "hydra", "sqlmap", "wireshark", "aircrack-ng",
        "john", "nikto", "metasploit-framework", "gobuster",
        "dnsutils", "net-tools", "curl", "wget", "git",
        "python3-pip", "tor", "proxychains4", "openvpn"
    ]

    for paket in kali_paketleri:
        print(f"[+] {paket} yükleniyor...")
        os.system(f"sudo apt-get install -y {paket}")

def python_gereksinimleri():
    print("\n[*] Python pentest kütüphaneleri yükleniyor...\n")

    python_paketleri = [
        "requests", "scapy", "bs4", "colorama",
        "paramiko", "pycryptodome", "shodan",
    ]

    for paket in python_paketleri:
        print(f"[+] {paket} yükleniyor...")
        os.system(f"pip3 install {paket}")

def menu():
    banner()
    print("Otomatik kurulumu başlat?")
    print("[1] EVET")
    print("[2] HAYIR")

    secenek = input("0== ")

    if secenek == "1":
        kali_arac_kurulum()
        python_gereksinimleri()
        print("\n[✔] Kurulum tamamlandı!")
    else:
        print("Çıkılıyor...")

menu()
