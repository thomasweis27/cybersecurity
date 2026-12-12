# Cipher Identification and Steganography (NCL Write-Up)

This write-up covers how I approached the Cryptography challenges in the National Cyber League (NCL). Each challenge gave me ciphertext, or an image with a message hidden inside, and the goal was to recover the plaintext flag. Flags in these challenges start with `SKY-`.

**Category:** Cryptography · **Tools:** [dCode Cipher Identifier](https://www.dcode.fr/cipher-identifier), a plain text editor

## Identifying and decoding ciphers

Most cryptography challenges didn't say which cipher was used, so the first problem was identifying it. Rather than guess, I pasted each ciphertext into dCode's cipher identifier. If the challenge title or description gave a hint, I added it as a keyword, since that noticeably improved the ranking.

<p align="center">
<img src="https://github.com/user-attachments/assets/3ec9619c-70d4-46bb-b0c2-5d6e74259882" width="750" alt="dCode cipher identifier with ciphertext entered">
</p>

The identifier returned a list of likely ciphers, ranked by probability. I worked down the list, opening the decoder for each candidate and running the ciphertext through it. When the output was readable English, I had the right cipher. When it was nonsense, I either changed that cipher's settings (such as the shift or key) or moved to the next candidate.

This approach solved most of the cryptography challenges quickly. It also taught me to recognize common ciphers on sight, which made later rounds faster.

## Finding a message hidden in an image

The steganography challenges hid the flag inside an image file. Dedicated steganography tools exist, but I started with the lowest-effort check: opening the image in a text editor instead of an image viewer.

<p align="center">
<img src="https://github.com/user-attachments/assets/b304acef-8542-48d8-9755-082c9c783223" width="600" alt="Image file opened in a text editor showing raw bytes">
</p>

Most of the file was unreadable binary, but text appended to or embedded in an image stays readable. Because I knew every flag starts with `SKY-`, I searched the raw contents for that prefix. When the flag wasn't there directly, I looked for other readable strings. In one challenge, those strings were a short piece of embedded code rather than the flag itself.

This doesn't solve every steganography challenge, since some hide data in the pixel values themselves. Still, it was a fast first check that often found the answer before I needed heavier tools.

## What I took away

- Spend a few seconds identifying the problem before trying to solve it. The cipher identifier turned guesswork into a short, ranked list.
- Known flag formats are a useful search key when sorting through raw data.
- Try the simplest inspection first, and save specialized tools for when it fails.

Source notes: [Cryptography guide](../../National%20Cyber%20League%20%28NCL%29/Guides%20%26%20Python%20Scripts/Cryptography.md)
