"""메일 보내기(표준 라이브러리 smtplib). 설정이 없으면 서버 창에 내용을 출력합니다(개발·시연용)."""
import smtplib
import ssl
from email.message import EmailMessage
from email.utils import formataddr
from .config import SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASSWORD, MAIL_FROM, MAIL_FROM_NAME


def configured():
    return bool(SMTP_USER and SMTP_PASSWORD)


def send(to, subject, body):
    if not configured():
        print(f'\n[메일 미설정 · 실제로 보내지 않음] 받는 사람: {to}\n제목: {subject}\n{body}\n', flush=True)
        return
    message = EmailMessage()
    message['From'] = formataddr((MAIL_FROM_NAME, MAIL_FROM))
    message['To'] = to
    message['Subject'] = subject
    message.set_content(body)
    with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=15) as smtp:
        smtp.starttls(context=ssl.create_default_context())
        smtp.login(SMTP_USER, SMTP_PASSWORD)
        smtp.send_message(message)
