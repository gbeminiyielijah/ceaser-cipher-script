def caesar_cipher(text, shift, mode="encrypt"):
    """Encrypt or decrypt text using a Caesar cipher.

    Args:
        text: Input string to transform.
        shift: Integer shift amount.
        mode: Either "encrypt" or "decrypt".
    """
    normalized_mode = mode.lower()
    if normalized_mode not in {"encrypt", "decrypt"}:
        raise ValueError("mode must be 'encrypt' or 'decrypt'")

    result = ""
    for char in text:
        if char.isalpha():
            start = ord("A") if char.isupper() else ord("a")
            if normalized_mode == "encrypt":
                shifted_char = chr((ord(char) - start + shift) % 26 + start)
            else:
                shifted_char = chr((ord(char) - start - shift) % 26 + start)
            result += shifted_char
        else:
            result += char
    return result

if __name__ == "__main__":
    # Interactive usage
    text = input("Enter text: ")

    while True:
        try:
            key = int(input("Enter shift key (integer): "))
            break
        except ValueError:
            print("Invalid key. Please enter an integer.")

    while True:
        mode = input("Choose mode (encrypt/decrypt): ").strip().lower()
        if mode in {"encrypt", "decrypt"}:
            break
        print("Invalid mode. Please type 'encrypt' or 'decrypt'.")

    output_text = caesar_cipher(text, key, mode=mode)
    print(f"Result: {output_text}")
