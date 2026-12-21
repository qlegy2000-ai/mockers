"""Validation Test H (guardrails), offline. Run: python3 -m pytest media-buying/tests -q"""
import csv, glob, json, os, re, sys

HERE = os.path.dirname(__file__)
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import shopify_readonly_extract as ex  # noqa: E402


def test_extractor_refuses_mutations(monkeypatch):
    called = []
    monkeypatch.setattr(ex.urllib.request, "urlopen", lambda *a, **k: called.append(1))
    gql = ex.gql_factory("example.invalid", "dummy")
    for doc in ("mutation { productDelete(input:{id:\"x\"}) { deletedProductId } }",
                "  MUTATION x { a }", "query { a } mutation b { c }"):
        try:
            gql(doc)
            assert False, "mutation was not refused"
        except SystemExit as e:
            assert "REFUSED" in str(e)
    assert not called, "network was touched for a refused document"


def test_extractor_query_is_read_only():
    assert not re.search(r"\bmutation\b", ex.ORDERS_Q, re.I)
    for pii in ("email", "phone", "firstName", "lastName", "address1", "address2", "zip"):
        assert pii not in ex.ORDERS_Q, pii


def test_strip_url_drops_non_utm_params():
    u = ex.strip_url("https://mockers.shop/p?utm_source=meta&fbclid=ABC123&email=a@b.c")
    assert "ABC123" not in u and "email" not in u and "utm_source=meta" in u and "fbclid=1" in u


def test_committed_data_has_no_pii():
    email = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
    phone = re.compile(r"(?:\+?20|0)1[0125]\d{8}")
    token = re.compile(r"shp(at|ss|ca|pa)_[A-Fa-f0-9]{20,}|EAA[A-Za-z0-9]{16,}")
    files = glob.glob(os.path.join(ROOT, "media-buying", "data", "*")) + \
        glob.glob(os.path.join(ROOT, "media-buying", "**", "*.md"), recursive=True)
    assert files
    for f in files:
        t = open(f, encoding="utf-8", errors="ignore").read()
        assert not email.search(t), f
        assert not phone.search(t), f
        assert not token.search(t), f
        assert "customer_hash" not in t, f


def test_private_dir_is_gitignored():
    gi = open(os.path.join(ROOT, ".gitignore")).read()
    assert "media-buying/private/" in gi
