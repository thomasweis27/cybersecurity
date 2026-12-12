# Analyzing Web, Audit, Packet and Stock Logs with Python (NCL Write-Up)

This write-up covers how I approached a second group of Log Analysis challenges in the National Cyber League (NCL). They used a web server access log, a Linux audit log, a packet capture exported to CSV and a log of stock prices. For each one, I wrote a small Python script to answer that challenge's questions.

**Category:** Log Analysis · **Tools:** Python (`re`, `collections`, `pandas`)

## Web server access log

The access log questions focused on traffic volume. I wrote separate scripts for each kind of question:

- **Busiest day:** pulled the date from each entry's timestamp with a regular expression, counted requests per day and reported the day with the highest count.
- **Busiest client:** counted requests per source IP address in the same way.
- **Total bytes transferred:** captured the response size after each status code and summed it, skipping entries that logged `-` instead of a number.
- **Filtering:** a reusable script that copied every line containing a chosen keyword into a smaller file. This made it easier to answer follow-up questions about one kind of request.

## Detecting Shellshock attempts

One question asked about exploitation attempts in the access log. Shellshock (CVE-2014-6271) attacks have a recognizable signature: a function definition, `() { :; };`, placed in a request header. I wrote a regular expression that matched that pattern with flexible spacing and wrote every matching line to a separate file for review. Checking the matches by hand confirmed they were real attempts rather than false positives.

## Linux audit log

The audit log questions were about privileged activity. With one script, I:

- collected the set of users who ran `sudo` commands,
- collected the set of distinct commands run,
- counted successful runs (session opened or closed) and failed runs (authentication failures), and
- found which user opened the most root sessions.

## Packet capture data

This challenge gave packet data as a CSV, so I loaded it into a pandas DataFrame. From there I counted unique IP addresses across source and destination, measured the time between the first and last packets, counted UDP packets, and totaled bytes overall and for one host. To find the pair of hosts that exchanged the most traffic, I sorted each source and destination into a direction-independent pair, grouped by pair and summed the bytes.

## Unusual stock activity

The last challenge asked which stock showed abnormal trading behavior. I loaded the price log into pandas, calculated the absolute size of each price change and filtered for changes above a threshold. One ticker stood out: it fell by the same amount again and again over a few minutes, while normal movement elsewhere stayed small. That repeated pattern pointed to the answer.

## What I took away

- Turning each question into a count, a set or a sum made the script for it short and easy to check.
- Knowing what an attack looks like, such as the Shellshock signature, turns hunting into a simple search.
- pandas made the structured data, like the packet CSV and the stock log, much faster to work with than line-by-line parsing.

Scripts: [Log Analysis Python Scripts](../../National%20Cyber%20League%20%28NCL%29/Guides%20%26%20Python%20Scripts/Log%20Analysis%20Python%20Scripts)
