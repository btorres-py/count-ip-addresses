# Convierte una IPv4 en un número entero: cada parte es un "dígito" en base 256.
def ip_to_int(ip):
    number = 0
    for octet in ip.split("."):
        number = number * 256 + int(octet)
    return number

# La cantidad de direcciones entre dos IP (incluyendo la primera y excluyendo
# la última) es la diferencia entre sus valores numéricos.
def ips_between(start, end):
    start_init = ip_to_int(start)
    end_init = ip_to_int(end)
    return end_init - start_init

if __name__ == "__main__":
    print(ips_between("10.0.0.0" , "10.0.0.50"))     # 50
    print(ips_between("10.0.0.0" , "10.0.1.0"))      # 256
    print(ips_between("20.0.0.10" , "20.0.1.0"))     # 246
    print(ips_between("0.0.0.0" , "255.255.255.255")) # 4294967295
