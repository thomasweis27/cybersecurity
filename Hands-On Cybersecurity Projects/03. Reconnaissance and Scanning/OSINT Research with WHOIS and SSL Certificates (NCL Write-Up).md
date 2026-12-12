# OSINT Research with WHOIS and SSL Certificates (NCL Write-Up)

This write-up covers how I approached the Open Source Intelligence (OSINT) challenges in the National Cyber League (NCL). These challenges asked questions about real, publicly available information, such as who registered a domain or who issued a site's certificate.

**Category:** Open Source Intelligence · **Tools:** web search, [WHOIS lookup](https://www.whois.com/whois/), browser certificate viewer

## Process

I worked from easiest to hardest. Many of the easier questions could be answered with a well-phrased web search, so I cleared those first to bank points without losing accuracy.

For the harder questions, I used the challenge title to choose the source. A challenge called "WHOIS," for example, pointed to a WHOIS lookup. The public registration record for the domain answered most of that group of questions.

Some questions used terms I needed to understand before I could find the answer. When a question asked for a domain's top-level domain (TLD), the WHOIS record didn't label it. A quick search for what a TLD is made the answer obvious from the domain name itself. I treated unfamiliar terms as a research step instead of guessing.

One question asked who issued Cyber Skyline's SSL certificate. I opened the site in Chrome, clicked the connection details next to the address bar and viewed the certificate. Its issuer field gave me the answer.

## What I took away

- Much useful intelligence is public. The skill is knowing which source holds it.
- The challenge title or wording often names the tool to use.
- Looking up an unfamiliar term first was faster, and more accurate, than guessing.

Source notes: [Open Source Intelligence guide](../../National%20Cyber%20League%20%28NCL%29/Guides%20%26%20Python%20Scripts/Open%20Source%20Intelligence.md)
