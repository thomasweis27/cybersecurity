# Bind and Reverse Shells with Netcat and Python

## Section 1: Remote Shells using NetCat

**Step 1:** Use the “ip addr” command to obtain its IP address on eth0.

![Screenshot 1](Screenshots/Bind%20and%20Reverse%20Shells%20with%20Netcat%20and%20Python/image01.png)

**Step 2:** Copy the Windows version of Netcat over to Metasploitable 3.

![Screenshot 2](Screenshots/Bind%20and%20Reverse%20Shells%20with%20Netcat%20and%20Python/image02.png)

**Step 3:** On Metasploitable 3, open the web browser and go to http://192.168.1.100:8080.

![Screenshot 3](Screenshots/Bind%20and%20Reverse%20Shells%20with%20Netcat%20and%20Python/image03.png)

**Step 4:** Download the nc.exe file from Kali Linux.

![Screenshot 4](Screenshots/Bind%20and%20Reverse%20Shells%20with%20Netcat%20and%20Python/image04.png)

**Step 5:** Start a listener (server) on Kali Linux.

![Screenshot 5](Screenshots/Bind%20and%20Reverse%20Shells%20with%20Netcat%20and%20Python/image05.png)

**Step 6:**  Open the Windows Command Prompt and connect to Kali Linux (listener).

![Screenshot 6](Screenshots/Bind%20and%20Reverse%20Shells%20with%20Netcat%20and%20Python/image06.png)

**Step 7:** Type messages into the Metasploitable 3 server and see them appear on the Kali shell.

![Screenshot 7](Screenshots/Bind%20and%20Reverse%20Shells%20with%20Netcat%20and%20Python/image07.png)

## Section 2: Creating a Bind Shell

**Step 1:** Start a listener that binds to the native bash shell.

![Screenshot 8](Screenshots/Bind%20and%20Reverse%20Shells%20with%20Netcat%20and%20Python/image08.png)

**Step 2:** Open the Windows Command Prompt and establish a Netcat connection to Kali Linux (listener).

![Screenshot 9](Screenshots/Bind%20and%20Reverse%20Shells%20with%20Netcat%20and%20Python/image09.png)

**Step 3:** Execute Linux-based commands from the Windows Command Prompt.

![Screenshot 10](Screenshots/Bind%20and%20Reverse%20Shells%20with%20Netcat%20and%20Python/image10.png)

## Section 3: Creating a Reverse Shell

**Step 1:** Open the Terminal and set up a listener using Netcat.

![Screenshot 11](Screenshots/Bind%20and%20Reverse%20Shells%20with%20Netcat%20and%20Python/image11.png)

**Step 2:** Open the Windows Command Prompt and create a reverse connection to the listener.

![Screenshot 12](Screenshots/Bind%20and%20Reverse%20Shells%20with%20Netcat%20and%20Python/image12.png)

**Step 3:** Use the Kali machine terminal to run Windows commands.

![Screenshot 13](Screenshots/Bind%20and%20Reverse%20Shells%20with%20Netcat%20and%20Python/image13.png)

# Crafting Your Own Reverse Shell

## Section 1:  Writing a Reverse Shell Client

**Step 1:** Create a Python file using Nano:

![Screenshot 14](Screenshots/Bind%20and%20Reverse%20Shells%20with%20Netcat%20and%20Python/image14.png)

**Step 2:** Add the Python code to the nano program.

![Screenshot 15](Screenshots/Bind%20and%20Reverse%20Shells%20with%20Netcat%20and%20Python/image15.png)

## Section 2:  Writing a TCP Server (Listener)

**Step 1:** Create a Python file using Nano:

![Screenshot 16](Screenshots/Bind%20and%20Reverse%20Shells%20with%20Netcat%20and%20Python/image16.png)

**Step 2:** Add the Python code to the nano program.

![Screenshot 17](Screenshots/Bind%20and%20Reverse%20Shells%20with%20Netcat%20and%20Python/image17.png)

## Section 3: Load Reverse Shell onto the Target

**Step 1:** Start a web server. Then gain access to Metasploitable through ftp connection.

![Screenshot 18](Screenshots/Bind%20and%20Reverse%20Shells%20with%20Netcat%20and%20Python/image18.png)

![Screenshot 19](Screenshots/Bind%20and%20Reverse%20Shells%20with%20Netcat%20and%20Python/image19.png)

**Step 2:** Create a folder on the Metasploitable device and send the Python file to that device.

![Screenshot 20](Screenshots/Bind%20and%20Reverse%20Shells%20with%20Netcat%20and%20Python/image20.png)

**Step 3:** Start the client and server shells on their respective devices and test commands to confirm a successful connection.

![Screenshot 21](Screenshots/Bind%20and%20Reverse%20Shells%20with%20Netcat%20and%20Python/image21.png)

![Screenshot 22](Screenshots/Bind%20and%20Reverse%20Shells%20with%20Netcat%20and%20Python/image22.png)

![Screenshot 23](Screenshots/Bind%20and%20Reverse%20Shells%20with%20Netcat%20and%20Python/image23.png)

## Section 4: Botnets

**Step 1:** Create a file and insert the text “ping 172.217.9.206” in the file.

![Screenshot 24](Screenshots/Bind%20and%20Reverse%20Shells%20with%20Netcat%20and%20Python/image24.png)

**Step 2:** Create a bot client.

![Screenshot 25](Screenshots/Bind%20and%20Reverse%20Shells%20with%20Netcat%20and%20Python/image25.png)

**Step 3:** Use the client to ping a server.

![Screenshot 26](Screenshots/Bind%20and%20Reverse%20Shells%20with%20Netcat%20and%20Python/image26.png)

![Screenshot 27](Screenshots/Bind%20and%20Reverse%20Shells%20with%20Netcat%20and%20Python/image27.png)
