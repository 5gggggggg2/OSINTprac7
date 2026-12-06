import ssl
import socket
from cryptography import x509
from cryptography.hazmat.backends import default_backend

DOMAIN = "cornell.edu"


def get_certificate_info():
    ctx = ssl.create_default_context()
    # Отключаем проверку, чтобы прочитать сертификат в любом окружении
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE

    try:
        with socket.create_connection((DOMAIN, 443), timeout=10) as sock:
            with ctx.wrap_socket(sock, server_hostname=DOMAIN) as ssock:
                # Получаем сертификат в бинарном виде (DER)
                der_cert = ssock.getpeercert(binary_form=True)

                # Парсим сертификат с помощью cryptography
                cert = x509.load_der_x509_certificate(der_cert, default_backend())

                print(f"--- Сертификат для {DOMAIN} ---")
                print(f"Issuer (Кто выдал): {cert.issuer.rfc4514_string()}")
                print(f"Subject (Кому выдан): {cert.subject.rfc4514_string()}")
                print(f"Not Before (Начало действия): {cert.not_valid_before_utc}")
                print(f"Not After (Окончание действия): {cert.not_valid_after_utc}")

                # Извлекаем SAN (альтернативные имена)
                try:
                    san_ext = cert.extensions.get_extension_for_class(x509.SubjectAlternativeName)
                    print("\nSAN (Subject Alternative Names):")
                    for san in san_ext.value.get_values_for_type(x509.DNSName):
                        print(f"  {san}")
                except x509.ExtensionNotFound:
                    print("\nSAN: не найден")

    except Exception as e:
        print(f"Ошибка: {e}")


if __name__ == "__main__":
    get_certificate_info()