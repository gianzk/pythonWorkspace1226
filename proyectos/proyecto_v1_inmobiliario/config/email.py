class EmailService:
    """Servicio de envio de correos (SMTP)."""

    def __init__(self):
        # TODO: completa con tus credenciales (ej. Mailtrap). No las subas al repositorio.
        self.smtp_server = ""
        self.smtp_port = 0
        self.username = ""
        self.password = ""
        self.sender_email = ""
        self.sender_name = ""

    def send_email(self, to_email, subject, message, html_message=None, attachments=None):
        """TODO: enviar el correo con smtplib + MIMEMultipart.

        Retorna True si se envio, False en caso contrario.
        """
        raise NotImplementedError