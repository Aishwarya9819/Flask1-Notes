import smtplib  #to send email from one to other mail
from email.message import EmailMessage  #its a module used to create email template
def send_mail(to,subject,body):
    server = smtplib.SMTP_SSL('smtp.gmail.com',465) #465(ssl) or 587(tls) port no
    #creating a server obj for a gmail
    #lib is smtplib and SMTP_SSL is a class and we need to connect the domain with its port address
    server.login('plaishwarya2003@gmail.com','nyeo sfsl ytsn zkea') # secrectkey as app password
    #login to gmail
    #APP PASSWORD is gennerated from mail app passwords and created
    msg = EmailMessage()
    msg['FROM'] = 'plaishwarya2003@gmail.com'
    msg['TO'] = to
    msg['SUBJECT'] = subject
    msg.set_content(body)
    server.send_message(msg)
    server.close()