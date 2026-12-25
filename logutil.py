"""Hilfsfunktionen fuer Log-Ausgaben."""
import re

# rtmp://benutzer:passwort@host/... -> rtmp://***@host/...
# Bis zum letzten "@" der URL: ein Passwort darf selbst "@" oder "/" enthalten.
# Steht ein "@" erst im Pfad, verschwindet auch der Hostname; im Zweifel lieber
# zu viel maskieren als einen Teil des Passworts im Journal.
_USERINFO = re.compile(r'(?P<scheme>[A-Za-z][A-Za-z0-9+.-]*://)[^\s\'"]+@')
# ...?user=admin&password=geheim -> ...?user=***&password=***
_QUERY_SECRET = re.compile(
    r'(?P<key>[?&;](?:user|username|usr|password|passwd|pass|pwd|token|key|secret)=)[^&\s\'"]*',
    re.IGNORECASE)


def mask_credentials(text):
    """Ersetzt Zugangsdaten in URLs (Userinfo und Query-Parameter) durch ***."""
    # Query zuerst: sonst gaelte ein "@" in einem Query-Passwort als Ende der
    # Userinfo, und der Rest des Passworts bliebe stehen.
    text = _QUERY_SECRET.sub(r'\g<key>***', str(text))
    return _USERINFO.sub(r'\g<scheme>***@', text)
