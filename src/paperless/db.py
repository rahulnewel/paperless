import gnupg
from django.conf import settings


class GnuPG:
    """
    A handy singleton to use when handling encrypted files.
    """

    try:
        gpg = gnupg.GPG(gnupghome=settings.GNUPG_HOME)
    except (OSError, ValueError):
        gpg = None

    @classmethod
    def decrypted(cls, file_handle, passphrase=None):
        if not passphrase:
            passphrase = settings.PASSPHRASE

        return cls.gpg.decrypt_file(file_handle, passphrase=passphrase).data
