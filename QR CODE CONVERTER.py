import qrcode as z
import os
print("This program can convert text into QR Code :)")
choice=input("Enter your choice\n"
             "P->Paragraph Format\n"
             "N->New Line Format\n"
             "-->").upper()
print("Please try using full stops after end of sentence:) basic grammar yknow:)")
text=input("Enter your Text\n"
           "-->")
if choice=="N":
    text1="\n".join(text.split("."))
    miget=z.make(text1)
    miget.save("newline.png")
    os.startfile("newline.png")
if choice=="P":
    miget1=z.make(text)
    miget1.save("paraqr.png")
    os.startfile("paraqr.png")
