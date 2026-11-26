"""
simple_ip_list.py
-----------------
Beginner version: ask for a network, save every 5th IP into a CSV file.
Only uses built-in Python modules - nothing to install.
"""

import csv
import ipaddress

# ---- Step 1: ask the user for the network ----
cidr = input("Enter network (example 10.0.0.0/16): ")
step = 5  # change this number to pick a different interval

# ---- Step 2: turn the text into a network object ----
network = ipaddress.ip_network(cidr)

# ---- Step 3: collect every 5th IP into a list ----
selected = []      # empty list to store the IPs we want
counter = 0        # counts every address we look at

for ip in network:
    if counter % step == 0:      # 0, 5, 10, 15 ... -> keep it
        selected.append(str(ip)) # str() turns the IP object into text
    counter = counter + 1

# ---- Step 4: write the list into a CSV file ----
filename = "ip_list.csv"

with open(filename, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["number", "ip_address"])   # the header row

    row_number = 1
    for ip in selected:
        writer.writerow([row_number, ip])
        row_number = row_number + 1

# ---- Step 5: tell the user what happened ----
print("Network:", cidr)
print("Total addresses:", network.num_addresses)
print("Saved", len(selected), "IPs into", filename)
