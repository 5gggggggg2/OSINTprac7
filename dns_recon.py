import dns.resolver

DOMAIN = "cornell.edu"  # вынесено в начало — требование чек-листа

def query(record_type):
    try:
        answers = dns.resolver.resolve(DOMAIN, record_type, lifetime=5)
        return [str(r) for r in answers]
    except (dns.resolver.NoAnswer, dns.resolver.NXDOMAIN,
            dns.resolver.NoNameservers, dns.exception.Timeout):
        return []

if __name__ == "__main__":
    print(f"DNS-разведка для {DOMAIN}\n")
    for rtype in ["A", "MX", "NS", "TXT"]:
        records = query(rtype)
        print(f"--- {rtype} ---")
        if records:
            for r in records:
                print(f"  {r}")
        else:
            print("  (запись отсутствует)")
        print()