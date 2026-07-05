import socket

print("=== CHaOSY TACTICAL PORT SCANNER ===")

# 1. Nurodome taikinį (target). Testavimui naudosime Google DNS serverį
target_host = "8.8.8.8"

# 2. Sąrašas prievadų (ports), kuriuos norime patikrinti
# 21 = FTP (failai), 22 = SSH (valdymas), 80 = HTTP (svetainė), 443 = HTTPS (saugi svetainė)
ports_to_scan = [21, 22, 80, 443]

print(f"Scanning target: {target_host}\n")

# 3. Sukame ciklą per kiekvieną prievadą
for port in ports_to_scan:
    # Sukuriame tinklo jungtį (socket)
    # AF_INET reiškia IPv4, SOCK_STREAM reiškia TCP protokolą
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # Nustatome, kad jei serveris neatsako per 2 sekundes, judame toliau
    s.settimeout(2.0)
    
    # Bandom jungtis. connect_ex grąžina 0, jei durys ATIDARYTOS
    result = s.connect_ex((target_host, port))
    
    if result == 0:
        print(f"[+] Port {port} is OPEN! (Potential entry point)")
    else:
        print(f"[-] Port {port} is closed.")
        
    # Uždarome jungtį, kad nepaliktume pėdsakų
    s.close()

print("\nScan completed successfully.")