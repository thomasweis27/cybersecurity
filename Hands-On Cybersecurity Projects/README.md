# Hands-On Cybersecurity Projects

Labs from my ethical hacking coursework at Wittenberg University and write-ups from Capture the Flag (CTF) and National Cyber League (NCL) challenges. Every lab ran in an isolated virtual lab (Kali Linux, pfSense and Metasploitable) or against targets built for practice, such as `zonetransfer.me`.

## Lab setup

| Project | Type | Covers | Files |
|---|---|---|---|
| [Building a Virtual Security Lab with VirtualBox and pfSense](Building%20a%20Virtual%20Security%20Lab%20with%20VirtualBox%20and%20pfSense.md) | Lab | VirtualBox, pfSense, Kali Linux and Metasploitable |  |
| [Adding a Metasploitable 3 VM from the Command Line](Adding%20a%20Metasploitable%203%20VM%20from%20the%20Command%20Line.md) | Lab | Adding a target VM and confirming the lab network |  |

## Network analysis

| Project | Type | Covers | Files |
|---|---|---|---|
| [ARP Spoofing with Python and Scapy](ARP%20Spoofing%20with%20Python%20and%20Scapy.md) | Lab | ARP tables and a Python ARP spoofer | [arp_spoofer.py](Python%20Scripts/arp_spoofer.py) |
| [Packet Analysis with Wireshark](Packet%20Analysis%20with%20Wireshark.md) | Lab | Reading and analyzing packet captures |  |

## Reconnaissance and scanning

| Project | Type | Covers | Files |
|---|---|---|---|
| [Open-Source Intelligence (OSINT) Reconnaissance](Open-Source%20Intelligence%20%28OSINT%29%20Reconnaissance.md) | Lab | Domain ownership, WHOIS and passive recon | [Findings (.zip)](Open-Source%20Intelligence%20%28OSINT%29%20Reconnaissance%20-%20Findings.zip) |
| [DNS Enumeration with dnsenum and dnsrecon](DNS%20Enumeration%20with%20dnsenum%20and%20dnsrecon.md) | Lab | DNS records and zone transfers |  |
| [Port and Service Scanning with Nmap](Port%20and%20Service%20Scanning%20with%20Nmap.md) | Lab | Port, service and version scanning |  |
| [Host Discovery and Target Profiling with Nmap](Host%20Discovery%20and%20Target%20Profiling%20with%20Nmap.md) | Lab | netdiscover, OS detection and SMB scripts |  |
| [Vulnerability Scanning with Tenable Nessus](Vulnerability%20Scanning%20with%20Tenable%20Nessus.md) | Lab | Scanning vulnerable machines and reading results |  |

## Exploitation and access

| Project | Type | Covers | Files |
|---|---|---|---|
| [SQL Injection with SQLMap and Burp Suite](SQL%20Injection%20with%20SQLMap%20and%20Burp%20Suite.md) | Lab | SQL injection, Hashcat and Hydra | [sql_injection.py](Python%20Scripts/sql_injection.py) |
| [Bind and Reverse Shells with Netcat and Python](Bind%20and%20Reverse%20Shells%20with%20Netcat%20and%20Python.md) | Lab | Netcat shells, a Python reverse shell, botnet basics | [reverse_shell.py](Python%20Scripts/reverse_shell.py), [revShellServer.py](Python%20Scripts/revShellServer.py) |
| [Exploiting FTP and SMB (EternalBlue) with Metasploit](Exploiting%20FTP%20and%20SMB%20%28EternalBlue%29%20with%20Metasploit.md) | Lab | vsftpd 2.3.4 backdoor, EternalBlue, cracking dumped hashes |  |
| [Pass-the-Hash and SSH Exploitation](Pass-the-Hash%20and%20SSH%20Exploitation.md) | Lab | pth-winexe, Impacket and SSH access |  |

## Password cracking

| Project | Type | Covers | Files |
|---|---|---|---|
| [Password Attacks with Hydra, Ncrack, CeWL and Crunch](Password%20Attacks%20with%20Hydra%2C%20Ncrack%2C%20CeWL%20and%20Crunch.md) | Lab | Online RDP attacks and custom wordlists |  |
| [WiFi Password Cracking with Hashcat (CTF Write-Up)](WiFi%20Password%20Cracking%20with%20Hashcat%20%28CTF%20Write-Up%29.md) | CTF | Cracking a WPA passphrase from the SSID and PMK |  |
| [Microsoft Office Password Cracking with Hashcat (CTF Write-Up)](Microsoft%20Office%20Password%20Cracking%20with%20Hashcat%20%28CTF%20Write-Up%29.md) | CTF | Recovering the password on a protected .pptx |  |

## National Cyber League (NCL) write-ups

How I worked through challenges in the [National Cyber League](https://nationalcyberleague.org/). These write-ups describe my process and leave out the answers. The step-by-step guides I wrote for Wittenberg students are in [Guides & Python Scripts](../National%20Cyber%20League%20%28NCL%29/Guides%20%26%20Python%20Scripts).

| Project | Category | Covers |
|---|---|---|
| [Cipher Identification and Steganography (NCL Write-Up)](Cipher%20Identification%20and%20Steganography%20%28NCL%20Write-Up%29.md) | Cryptography | Identifying unknown ciphers and finding messages hidden in images |
| [Reverse-Engineering Password Checks (NCL Write-Up)](Reverse-Engineering%20Password%20Checks%20%28NCL%20Write-Up%29.md) | Enumeration & Exploitation | Reading a password checker as constraints, plus reversing XOR |
| [Extracting a Hidden File from a Word Document (NCL Write-Up)](Extracting%20a%20Hidden%20File%20from%20a%20Word%20Document%20%28NCL%20Write-Up%29.md) | Forensics | Unpacking a .docx as a ZIP to find a hidden file |
| [OSINT Research with WHOIS and SSL Certificates (NCL Write-Up)](OSINT%20Research%20with%20WHOIS%20and%20SSL%20Certificates%20%28NCL%20Write-Up%29.md) | Open Source Intelligence | Domain registration records and certificate issuers |
| [Analyzing FTP and Login Logs with Python (NCL Write-Up)](Analyzing%20FTP%20and%20Login%20Logs%20with%20Python%20%28NCL%20Write-Up%29.md) | Log Analysis | FTP transfer totals, login counts and a SQLite database |
| [Analyzing Web, Audit, Packet and Stock Logs with Python (NCL Write-Up)](Analyzing%20Web%2C%20Audit%2C%20Packet%20and%20Stock%20Logs%20with%20Python%20%28NCL%20Write-Up%29.md) | Log Analysis | Traffic volume, Shellshock detection, sudo activity, packet data and stock anomalies |

Screenshots for each project are in [Screenshots](Screenshots), and the scripts I wrote are in [Python Scripts](Python%20Scripts). The lab reports were converted from Word to Markdown.

These projects are for education only. Use these techniques only on systems you own or are authorized to test.
