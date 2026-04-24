import qrcode
import os
import io
import base64

def Create_QR(url):
    try:
        #Genera el QR
        qr = qrcode.QRCode(
            version= 2,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(url)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")
        #Guardar en el Buffer
        buffer = io.BytesIO()
        img.save(buffer, format="PNG")
        #COnversion a base64
        img_str = base64.b64encode(buffer.getvalue()).decode()
        return img_str
    except Exception as e:
        return None
