from django.apps import AppConfig

class PdfConfig(AppConfig):
    name = 'pdf'

    def ready(self):
        import pdf.signals  # ✅ safe ici
