# Hands-On Cybersecurity Projects

Hands-on labs and challenge write-ups, grouped by skill area. The labs come from my ethical hacking coursework at Wittenberg University. The write-ups come from Capture the Flag (CTF) and [National Cyber League](https://nationalcyberleague.org/) (NCL) competitions. Every lab ran in an isolated virtual lab (Kali Linux, pfSense and Metasploitable) or against targets built for practice.

## Contents

- [Lab Setup](#lab-setup)
- [Network Analysis](#network-analysis)
- [Reconnaissance and Scanning](#reconnaissance-and-scanning)
- [Exploitation](#exploitation)
- [Password Cracking](#password-cracking)
- [Log Analysis](#log-analysis)
- [Cryptography and Forensics](#cryptography-and-forensics)

## Lab Setup

Building and configuring the isolated virtual lab used for every hands-on project. Folder: [`01. Lab Setup`](01.%20Lab%20Setup)

- **[Building a Virtual Security Lab with VirtualBox and pfSense](01.%20Lab%20Setup/Building%20a%20Virtual%20Security%20Lab%20with%20VirtualBox%20and%20pfSense.md)**  
  VirtualBox, a pfSense firewall, Kali Linux and Metasploitable on an isolated network
- **[Adding a Metasploitable 3 VM from the Command Line](01.%20Lab%20Setup/Adding%20a%20Metasploitable%203%20VM%20from%20the%20Command%20Line.md)**  
  Adding a target VM and confirming it is reachable on the lab network

## Network Analysis

Capturing, reading and manipulating network traffic. Folder: [`02. Network Analysis`](02.%20Network%20Analysis)

- **[ARP Spoofing with Python and Scapy](02.%20Network%20Analysis/ARP%20Spoofing%20with%20Python%20and%20Scapy.md)**  
  Inspecting ARP tables and writing a Python ARP spoofer · [`arp_spoofer.py`](02.%20Network%20Analysis/Python%20Scripts/arp_spoofer.py)
- **[Packet Analysis with Wireshark](02.%20Network%20Analysis/Packet%20Analysis%20with%20Wireshark.md)**  
  Reading and analyzing packet captures

## Reconnaissance and Scanning

Gathering information about a target and finding its weaknesses. Folder: [`03. Reconnaissance and Scanning`](03.%20Reconnaissance%20and%20Scanning)

- **[Open-Source Intelligence (OSINT) Reconnaissance](03.%20Reconnaissance%20and%20Scanning/Open-Source%20Intelligence%20%28OSINT%29%20Reconnaissance.md)**  
  Domain ownership, WHOIS and passive reconnaissance · [findings (.zip)](03.%20Reconnaissance%20and%20Scanning/Open-Source%20Intelligence%20%28OSINT%29%20Reconnaissance%20-%20Findings.zip)
- **[OSINT Research with WHOIS and SSL Certificates (NCL Write-Up)](03.%20Reconnaissance%20and%20Scanning/OSINT%20Research%20with%20WHOIS%20and%20SSL%20Certificates%20%28NCL%20Write-Up%29.md)**  
  Domain registration records and certificate issuers
- **[DNS Enumeration with dnsenum and dnsrecon](03.%20Reconnaissance%20and%20Scanning/DNS%20Enumeration%20with%20dnsenum%20and%20dnsrecon.md)**  
  DNS records and zone transfers
- **[Port and Service Scanning with Nmap](03.%20Reconnaissance%20and%20Scanning/Port%20and%20Service%20Scanning%20with%20Nmap.md)**  
  Port, service and version scanning
- **[Host Discovery and Target Profiling with Nmap](03.%20Reconnaissance%20and%20Scanning/Host%20Discovery%20and%20Target%20Profiling%20with%20Nmap.md)**  
  netdiscover, OS detection and SMB scripts
- **[Vulnerability Scanning with Tenable Nessus](03.%20Reconnaissance%20and%20Scanning/Vulnerability%20Scanning%20with%20Tenable%20Nessus.md)**  
  Scanning vulnerable machines and reading the results

## Exploitation

Using discovered weaknesses to gain access in the lab. Folder: [`04. Exploitation`](04.%20Exploitation)

- **[SQL Injection with SQLMap and Burp Suite](04.%20Exploitation/SQL%20Injection%20with%20SQLMap%20and%20Burp%20Suite.md)**  
  SQL injection by hand and with automated tools · [`sql_injection.py`](04.%20Exploitation/Python%20Scripts/sql_injection.py)
- **[Bind and Reverse Shells with Netcat and Python](04.%20Exploitation/Bind%20and%20Reverse%20Shells%20with%20Netcat%20and%20Python.md)**  
  Netcat shells, a Python reverse shell and botnet basics · [`reverse_shell.py`](04.%20Exploitation/Python%20Scripts/reverse_shell.py), [`revShellServer.py`](04.%20Exploitation/Python%20Scripts/revShellServer.py)
- **[Exploiting FTP and SMB (EternalBlue) with Metasploit](04.%20Exploitation/Exploiting%20FTP%20and%20SMB%20%28EternalBlue%29%20with%20Metasploit.md)**  
  The vsftpd 2.3.4 backdoor, EternalBlue and cracking dumped hashes
- **[Pass-the-Hash and SSH Exploitation](04.%20Exploitation/Pass-the-Hash%20and%20SSH%20Exploitation.md)**  
  pth-winexe, Impacket and SSH access
- **[Reverse-Engineering Password Checks (NCL Write-Up)](04.%20Exploitation/Reverse-Engineering%20Password%20Checks%20%28NCL%20Write-Up%29.md)**  
  Reading a password checker as constraints and reversing XOR

## Password Cracking

Recovering passwords from hashes, protected files and network captures. Folder: [`05. Password Cracking`](05.%20Password%20Cracking)

- **[Password Attacks with Hydra, Ncrack, CeWL and Crunch](05.%20Password%20Cracking/Password%20Attacks%20with%20Hydra%2C%20Ncrack%2C%20CeWL%20and%20Crunch.md)**  
  Online RDP attacks and building custom wordlists
- **[WiFi Password Cracking with Hashcat (CTF Write-Up)](05.%20Password%20Cracking/WiFi%20Password%20Cracking%20with%20Hashcat%20%28CTF%20Write-Up%29.md)**  
  Cracking WPA passphrases from the SSID and PMK
- **[Microsoft Office Password Cracking with Hashcat (CTF Write-Up)](05.%20Password%20Cracking/Microsoft%20Office%20Password%20Cracking%20with%20Hashcat%20%28CTF%20Write-Up%29.md)**  
  Recovering the password on a protected PowerPoint file

## Log Analysis

Answering security questions from large log files with Python. Folder: [`06. Log Analysis`](06.%20Log%20Analysis)

- **[Analyzing FTP and Login Logs with Python (NCL Write-Up)](06.%20Log%20Analysis/Analyzing%20FTP%20and%20Login%20Logs%20with%20Python%20%28NCL%20Write-Up%29.md)**  
  FTP transfer totals, login counts and a SQLite database
- **[Analyzing Web, Audit, Packet and Stock Logs with Python (NCL Write-Up)](06.%20Log%20Analysis/Analyzing%20Web%2C%20Audit%2C%20Packet%20and%20Stock%20Logs%20with%20Python%20%28NCL%20Write-Up%29.md)**  
  Traffic volume, Shellshock detection, sudo activity and anomalies

## Cryptography and Forensics

Decoding hidden messages and recovering hidden files. Folder: [`07. Cryptography and Forensics`](07.%20Cryptography%20and%20Forensics)

- **[Cipher Identification and Steganography (NCL Write-Up)](07.%20Cryptography%20and%20Forensics/Cipher%20Identification%20and%20Steganography%20%28NCL%20Write-Up%29.md)**  
  Identifying unknown ciphers and finding messages hidden in images
- **[Extracting a Hidden File from a Word Document (NCL Write-Up)](07.%20Cryptography%20and%20Forensics/Extracting%20a%20Hidden%20File%20from%20a%20Word%20Document%20%28NCL%20Write-Up%29.md)**  
  Unpacking a .docx as a ZIP archive to find a hidden file

---

These projects are for education only. Use these techniques only on systems you own or are authorized to test.
