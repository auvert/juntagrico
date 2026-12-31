from django.apps import AppConfig

class AuvertConfig(AppConfig):
    name = 'auvert'
    verbose_name = "Genossenschaft auVert"

    def ready(self):
        from django.conf import settings
        from juntagrico.forms import RegisterMemberForm
        # juntagrico's agb_label() formats this via format_html() with NAMED
        # arguments, so the placeholder must be {organization}. A bare positional
        # {} raises IndexError on GET /signup/. format_html() escapes only the
        # arguments, so the literal links below are rendered as HTML.
        # The documents are linked here instead of using {documents}, because
        # juntagrico asks for consent to the bylaws in the membership step, which
        # is disabled (see MEMBERSHIP in settings.py).
        RegisterMemberForm.text['confirm_read'] = (
            'Hiermit beantrage ich meine Aufnahme in der {organization} '
            '(<a target="_blank" href="' + settings.BYLAWS + '">Statuten</a>). '
            'Ich habe das <a target="_blank" href="' + settings.BUSINESS_REGULATIONS + '">Betriebsreglement</a> '
            'gelesen und bin damit einverstanden.'
        )
