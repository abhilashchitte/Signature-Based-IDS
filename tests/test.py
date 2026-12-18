from scapy.all import DNS, DNSQR, IP, UDP, send

# Replace dst with your lab/test resolver IP and iface with your test interface
target_dns_ip = "192.168.1.4"
iface_name = "eth0"

packet = (
    IP(dst=target_dns_ip)
    / UDP(sport=54321, dport=53)
    / DNS(rd=1, qd=DNSQR(qname="whinmap.shop", qtype="A"))
)

send(packet, iface=iface_name, verbose=False)
print("Sent test DNS query for whinmap.shop")
