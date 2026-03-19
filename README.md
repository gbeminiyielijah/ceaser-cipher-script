# Caesar Cipher Script

A simple Python implementation of the Caesar Cipher for learning core cryptography concepts.

This project supports:
- Encryption
- Decryption
- Uppercase and lowercase letters
- Non-alphabetic characters (spaces, numbers, punctuation) preserved as-is
- Interactive terminal input

## Project Goal

The Caesar Cipher is a substitution cipher where each letter is shifted by a fixed number of positions in the alphabet.

Example with shift key 3:
- A -> D
- B -> E
- X -> A

This script demonstrates how modular arithmetic is used in classical cryptography.

## File Structure

- ceasar.py: Main Python script containing cipher logic and interactive user input.

## Requirements

- Python 3.x

## How to Run

1. Open terminal in the project folder.
2. Run:

```bash
python ceasar.py
```

3. Enter the requested inputs:
- Text to encrypt or decrypt
- Shift key (integer)
- Mode (encrypt or decrypt)

## Sample Run

```text
Enter text: HELLO
Enter shift key (integer): 3
Choose mode (encrypt/decrypt): encrypt
Result: KHOOR
```

```text
Enter text: KHOOR
Enter shift key (integer): 3
Choose mode (encrypt/decrypt): decrypt
Result: HELLO
```

## How the Script Works

1. Reads text input from user.
2. Validates the shift key as an integer.
3. Validates mode as encrypt or decrypt.
4. For each alphabetic character:
- Finds base (A or a)
- Applies shift using modulo 26
5. Keeps non-alphabetic characters unchanged.

## Educational Context

This project is useful for:
- Introductory cryptography practice
- Understanding substitution ciphers
- Learning Python string and character manipulation

## Credits

This project was completed as part of my coursework with International Cybersecurity and Digital Forensics Academy(ICDFA) Ethical Hacking and Digital Forensics Internship.

## License

This repository includes a LICENSE file. Refer to it for usage and distribution terms.
