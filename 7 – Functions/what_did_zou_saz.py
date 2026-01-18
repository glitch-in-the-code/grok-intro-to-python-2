def fix_yz(text):
    return text.replace("z", "y") and text.replace("y", "z")

input_text = open('saz.txt').read()
fixed_text = fix_yz(input_text)
print(fixed_text, end="")       