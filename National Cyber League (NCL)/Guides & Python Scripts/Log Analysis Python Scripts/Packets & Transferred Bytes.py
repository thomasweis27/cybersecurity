"""
Answers these questions about a packet capture exported to CSV (packets.csv):
* Q1: Number of unique IP addresses
* Q2: Time elapsed between the first and last packets (in ms)
* Q3: Number of UDP packets
* Q4: Total bytes transferred
* Q5: Total bytes sent by a specific IP address
* Q6: IP addresses that responded to a ping
* Q7: IP address pair with the largest network traffic
"""

import pandas as pd

# Load the CSV file
packets = pd.read_csv("packets.csv")

# Q1: Number of unique IP addresses
unique_ips = pd.concat([packets['src_ip'], packets['dst_ip']]).nunique()

# Q2: Time elapsed in milliseconds between the first and last packets
time_elapsed = int(packets['timestamp'].max() - packets['timestamp'].min())

# Q3: Number of UDP packets
udp_count = packets[packets['transport_proto'] == 'UDP'].shape[0]

# Q4: Total bytes transferred
total_bytes_transferred = packets['bytes_transferred'].sum()

# Q5: Total bytes sent by 146.75.33.44 (exclude received packets)
bytes_sent_by_ip = packets[packets['src_ip'] == '146.75.33.44']['bytes_transferred'].sum()

# Q6: IP address that responded to a ping
# Assuming "ping response" means packets where ICMP packets are present with an IP as the destination
ping_responders = packets[packets['tcp_flags'] == 'R']['dst_ip'].unique()

# Q7: IP address pair with the largest network traffic
# Group by src-dst pairs and sum bytes transferred to find the largest
packets['ip_pair'] = packets.apply(lambda x: tuple(sorted([x['src_ip'], x['dst_ip']])), axis=1)
traffic_by_pair = packets.groupby('ip_pair')['bytes_transferred'].sum()
largest_traffic_pair = traffic_by_pair.idxmax()

# Displaying the results
print("Q1: Number of unique IP addresses:", unique_ips)
print("Q2: Time elapsed between first and last packets (in ms):", time_elapsed)
print("Q3: Number of UDP packets:", udp_count)
print("Q4: Total bytes transferred:", total_bytes_transferred)
print("Q5: Total bytes sent by 146.75.33.44:", bytes_sent_by_ip)
print("Q6: IP addresses that responded to a ping:", ping_responders)
print("Q7: IP address pair with the largest network traffic:", f"{largest_traffic_pair[0]} <> {largest_traffic_pair[1]}")
