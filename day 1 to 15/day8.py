alphabet = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "y", "x", "y", "z"]

def caesar(original_text, shift_amount, incode_or_decode):
    output_text = ""
    if incode_or_decode == "decode":
        shift_amount *= -1

    for letter in original_text:

        if letter not in alphabet:
            output_text += letter
        else:
            shifted_position = alphabet.index(letter) + shift_amount
            shifted_position %= len(alphabet) + shift_amount
            output_text += alphabet[shifted_position]
    print(f"Here is the {incode_or_decode}d result: {output_text}")

should_continue = True

while should_continue:

    direction = input("Type 'encode' to encrypt, type 'decode' to decrpyt:\n")
    text = input("Type your message:\n")
    shift = int(input("Type the shift number:"))

    caesar(original_text=text, shift_amount=shift, incode_or_decode=direction)

    restart = input("Type 'Yes' if you want to go again. Otherwise, Type 'No'.\n").lower()
    if restart == "no":
        should_continue = False
        print("GoodBye")