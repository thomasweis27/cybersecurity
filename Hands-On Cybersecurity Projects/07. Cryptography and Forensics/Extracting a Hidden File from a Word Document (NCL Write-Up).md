# Extracting a Hidden File from a Word Document (NCL Write-Up)

This write-up covers how I approached the Forensics challenges in the National Cyber League (NCL). These challenges depended on understanding file formats: what a file really is, as opposed to what its extension says.

**Category:** Forensics · **Tools:** a text editor, the built-in zip extractor

## Inspecting files as raw text

My first move with any unknown forensics file was to open it in a text editor and search for useful terms, including the `SKY-` flag prefix. Even in binary files, readable strings such as file names, metadata and embedded text often show what's inside. This alone answered several of the easier challenges.

## Finding the hidden file

One challenge gave me a Word document that showed four images when opened normally. Opening the same file in a text editor showed the internal file names, `image1.png` through `image4.png`, and a fifth file that never appeared in the document. That extra file was the target.

![Raw contents of the Word document showing the extra file name](https://github.com/user-attachments/assets/bc4384d2-f751-4560-838d-75f9f7efb151)

The key insight was that a `.docx` file is a ZIP archive of XML files and media. I changed the extension from `.docx` to `.zip` and extracted it, which gave me direct access to every file inside the package, including the ones Word doesn't display.

![Extracting the renamed archive](https://github.com/user-attachments/assets/59b4bbb3-98d3-4eda-a0f6-04b0453ebc2d)

In the extracted media folder, I found the four expected images next to the extra file. Opening the extra file showed the flag.

![Media folder with the four images and the extra file](https://github.com/user-attachments/assets/3e5af774-f7e0-4a6e-832d-4bdae72b005b)

## What I took away

- File extensions describe how software should open a file, not what it contains.
- Many modern formats, including `.docx`, `.xlsx` and `.pptx`, are ZIP containers. Unpacking them shows content the application hides.
- Looking at raw strings first gave me a map of the file before I changed anything.

Source notes: [Forensics guide](../../National%20Cyber%20League%20%28NCL%29/Guides%20%26%20Python%20Scripts/Forensics.md)
