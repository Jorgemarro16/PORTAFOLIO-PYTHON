import smtplib
from email.message import EmailMessage

msg = EmailMessage()
msg.set_content("Hola, este es un mensaje automatico de python")
msg['Subject'] = 'Mensaje Automatico'
msg['From'] = 'rojemarro@gmail.com'
msg['To'] = 'rojemarro@gmail.com'

with smtplib.SMTP_SSL('smtp.gmail.com', 456) as smtp:
    smtp.login('rojemarro@gmail.com', 'bwrz zbyg mzzt buea')
    smtp.send_message(msg)

print("correo enviado automaticamente")