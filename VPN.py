import os
import requests
import base64
import subprocess

# Siber Renk Paleti
PURPLE = '\033[38;5;129m'
CYAN = '\033[38;5;51m'
GREEN = '\033[38;5;82m'
RED = '\033[38;5;196m'
WHITE = '\033[38;5;231m'
YELLOW = '\033[38;5;226m'
RESET = '\033[0m'

def banner():
    os.system('clear')
    print(f"{PURPLE}")
    print(r"  ____  _                      _            _     ")
    print(r" / ___|| |__   __ _  __| | _____      __  | |    ")
    print(r" \___ \| '_ \ / _` |/ _` |/ _ \ \ /\ / /  | |    ")
    print(r"  ___) | | | | (_| | (_| | (_) \ V  V /   |_|    ")
    print(f"{WHITE} |____/|_| |_|\__,_|\__,_|\___/ \_/\_/    (_)    ")
    print(f"\n      {PURPLE}>> {WHITE}SHADOWNOVA VPN-GATE V1.0 {PURPLE}<<{RESET}")
    print(f"    {CYAN}Professional Termux VPN Manager & Proxy{RESET}")
    print(f"       {RED}Secure Your Connection (2026){RESET}\n")

def get_vpn_list():
    print(f"{YELLOW}[!] Sunucu listesi çekiliyor, lütfen bekleyin...{RESET}")
    try:
        # VPN Gate API'den güncel listeyi çekiyoruz
        url = "http://www.vpngate.net/api/iphone/"
        r = requests.get(url)
        data = r.text.replace('\r', '')
        servers = [line.split(',') for line in data.split('\n') if len(line.split(',')) > 14]
        return servers[2:] # Başlıkları atla
    except:
        print(f"{RED}[-] Liste alınamadı. İnternet bağlantınızı kontrol edin.{RESET}")
        return []

def main():
    banner()
    # Gerekli kurulum kontrolü
    if not os.path.exists("/usr/bin/openvpn") and not os.path.exists("/data/data/com.termux/files/usr/bin/openvpn"):
        print(f"{RED}[!] OpenVPN kurulu değil! Lütfen 'pkg install openvpn' komutunu çalıştırın.{RESET}")
        return

    servers = get_vpn_list()
    if not servers: return

    print(f"{WHITE}Mevcut Sunucular (En İyi 5):{RESET}\n")
    print(f"{PURPLE}ID | ÜLKE       | HIZ (Mbps) | PING{RESET}")
    print("-" * 45)

    for i, s in enumerate(servers[:5]):
        print(f"{WHITE}[{i+1}] | {s[5]:10} | {float(s[7])/10**6:10.2f} | {s[8]}{RESET}")

    choice = input(f"\n{CYAN}Bağlanmak istediğiniz ID'yi seçin: {RESET}")
    
    try:
        idx = int(choice) - 1
        config_data = base64.b64decode(servers[idx][-1]).decode('utf-8')
        
        with open("shadow_vpn.ovpn", "w") as f:
            f.write(config_data)
        
        print(f"\n{GREEN}[+] Yapılandırma hazır. VPN başlatılıyor...{RESET}")
        print(f"{YELLOW}[!] Durdurmak için CTRL+C tuşlarına basın.{RESET}")
        
        # OpenVPN'i başlat
        subprocess.run(["openvpn", "--config", "shadow_vpn.ovpn"])
    except Exception as e:
        print(f"{RED}[-] Bir hata oluştu: {e}{RESET}")

if __name__ == "__main__":
    main()

