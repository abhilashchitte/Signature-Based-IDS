class TrafficAnalyzer:
    def __init__(self):
        self.total_packets = 0
        self.protocol_counts = {"TCP": 0, "UDP": 0, "OTHER": 0}
        self.ip_traffic = {}

    def update(self, packet_info):
        self.total_packets += 1
        proto = packet_info.get("protocol", "OTHER")
        if proto in self.protocol_counts:
            self.protocol_counts[proto] += 1
        else:
            self.protocol_counts["OTHER"] += 1
        
        src_ip = packet_info.get("src_ip")
        if src_ip:
            self.ip_traffic[src_ip] = self.ip_traffic.get(src_ip, 0) + 1

    def get_stats(self):
        return {
            "total_packets": self.total_packets,
            "protocols": self.protocol_counts,
            "top_ips": sorted(self.ip_traffic.items(), key=lambda x: x[1], reverse=True)[:5]
        }
