import demoji
demoji.download_codes()

print("Press 1 to remove emojis from text")
print("Press 2 to replace emoji from descriptive text")
print("Press 3 to detect emojis in the string")

choice=int(input("Please enter desired option -->"))


if choice==1:
    text=input("Enter text-->")
    al=demoji.replace(text,"")
    print(al)

if choice==2:
    text=input("Enter text-->")
    al=demoji.replace_with_desc(text)
    print(al)

if choice==3:
    text=input("Enter text-->")
    emojis=demoji.findall(text)
    print(emojis)