import qrcode

data = "https://www.jngretybon.com/post/abril-en-el-kinder"

img = qrcode.make(data)
img.save("Abril2020.png")

print("QR code generated!")