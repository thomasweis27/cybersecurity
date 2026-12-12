# Analyzing FTP and Login Logs with Python (NCL Write-Up)

This write-up covers how I approached several Log Analysis challenges in the National Cyber League (NCL) that used FTP server logs, login logs and a SQLite database. Each challenge asked questions that meant counting, totaling or comparing entries across a whole log, which would take far too long by hand.

**Category:** Log Analysis · **Tools:** text editor, Python (regular expressions), [Somacon's online counting tool](https://www.somacon.com/p568.php), [SQLite Viewer](https://sqliteviewer.app/)

## Getting oriented

I started each challenge by opening the log in a text editor and reading a sample of lines to learn the format. For simple questions, searching for a keyword from the question was enough. When I didn't recognize a term, such as which entry identified the SSH server, I looked it up before going further.

![Log file opened in a text editor](https://github.com/user-attachments/assets/5ce0ad9e-9362-4b3d-b67c-f9463b5a382d)

## Totaling FTP transfers

The vsftpd challenge asked how many bytes one account uploaded, and then how many it downloaded. Each transfer line held the username, the direction (`UPLOAD` or `DOWNLOAD`) and a byte count. I wrote a short Python script that kept only the lines with the right user and direction, pulled out the number before `bytes` with a regular expression and added them up. It also wrote each value to an output file, so I could spot-check the total against the log.

To answer the download question, I changed the direction keyword and reran the script.

## Counting users in a login log

The login log questions asked how many unique usernames appeared, which user had the most login attempts and how many attempts that user made. Instead of writing a separate script for each question, I split the work into two steps:

1. A Python script pulled the username that follows each IP address into a clean list.
2. I pasted that list into an online counting tool, which reported unique values and per-value counts at once.

This combination answered four questions in a few minutes. I used the same pattern to extract dates for the date-based questions. A third script grouped IP addresses by username to find which account logged in from the most unique addresses.

## Reading a SQLite database

One challenge supplied a SQLite file, which I had no local program to open. Rather than install a one-off tool, I used an in-browser SQLite viewer. I searched the tables with keywords from each question and switched between tables when a search came up empty.

![SQLite database opened in an online viewer](https://github.com/user-attachments/assets/68a68a09-2b4f-45e6-892f-cfbc9403802a)

## What I took away

- Learn the log's format before writing anything. The regular expressions are only as good as that understanding.
- Small single-purpose scripts were quicker to write and check than one large program.
- Combining a quick script with an existing tool often beat writing everything myself.

Scripts: [bytesCounter.py](../../National%20Cyber%20League%20%28NCL%29/Guides%20%26%20Python%20Scripts/NCL%20Python%20Scripts/bytesCounter.py) · [nameSeporator.py](../../National%20Cyber%20League%20%28NCL%29/Guides%20%26%20Python%20Scripts/NCL%20Python%20Scripts/nameSeporator.py) · [datesExtractor.py](../../National%20Cyber%20League%20%28NCL%29/Guides%20%26%20Python%20Scripts/NCL%20Python%20Scripts/datesExtractor.py) · [uniqueIPsPerName.py](../../National%20Cyber%20League%20%28NCL%29/Guides%20%26%20Python%20Scripts/NCL%20Python%20Scripts/uniqueIPsPerName.py)

Source notes: [Log Analysis guide](../../National%20Cyber%20League%20%28NCL%29/Guides%20%26%20Python%20Scripts/Log%20Analysis.md)
