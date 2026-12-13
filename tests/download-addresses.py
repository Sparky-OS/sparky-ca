# SPDX-FileCopyrightText: 2026 Daniel Campos Ramos
# SPDX-License-Identifier: GPL-3.0-or-later
"""A host served from two addresses, one of which answers the SHA-512 file's address with a redirect.

Measured on ITI's host on 2026-12-13: one of its three addresses redirected hashsha512.txt to a general page while the
other two served it, so a third of the refreshes failed with "Unknown error". The download asks each address in turn,
says each answer, and fails with every answer when no address serves the file."""
import hashlib
import http.server
import io
import json
import os
from pathlib import Path
import socket
import ssl
import subprocess
import sys
import tempfile
import threading
import zipfile

binary = str(Path(sys.argv[1]).resolve())
checks = 0


def checked(condition, message):
    global checks
    if not condition:
        raise AssertionError(message)
    checks += 1
    print(f"PASS {message}", flush=True)


def execute(args, success=True):
    result = subprocess.run([str(a) for a in args], capture_output=True, text=True, timeout=180, env=dict(os.environ, LC_ALL="C.UTF-8", LANGUAGE="en"))
    if success and result.returncode:
        raise AssertionError(f"Command failed: {args}: {result.stdout}{result.stderr}")
    return result


def make_certificate(name, issuer=None, ca=True, san=None):
    key = f"{name}.key"
    execute(["openssl", "req", "-new", "-newkey", "rsa:2048", "-nodes", "-keyout", key, "-out", f"{name}.csr", "-subj", f"/CN={name}"])
    extension = f"basicConstraints=critical,CA:{'TRUE' if ca else 'FALSE'}\nsubjectKeyIdentifier=hash\nauthorityKeyIdentifier=keyid,issuer\n"
    if san:
        extension += f"subjectAltName={san}\nextendedKeyUsage=serverAuth\n"
    Path(f"{name}.ext").write_text(extension)
    args = ["openssl", "x509", "-req", "-in", f"{name}.csr", "-out", f"{name}.pem", "-days", "3650", "-extfile", f"{name}.ext"]
    args += ["-CA", f"{issuer}.pem", "-CAkey", f"{issuer}.key", "-CAcreateserial"] if issuer else ["-signkey", key]
    execute(args)
    return Path(f"{name}.pem").read_bytes()


def handler(files, hosts):
    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            hosts.append(self.headers.get("Host", ""))
            body = files.get(self.path)
            if body is None:
                # what ITI's third address answered: a redirect to a general page over plain HTTP
                self.send_response(302)
                self.send_header("Location", "http://general-page.invalid/repositorio")
                self.send_header("Content-Length", "0")
                self.end_headers()
                return
            self.send_response(200)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            pass
    return Handler


class Server6(http.server.ThreadingHTTPServer):
    address_family = socket.AF_INET6


def serve(address, port, files, hosts, context):
    server = (Server6 if ":" in address else http.server.ThreadingHTTPServer)((address, port), handler(files, hosts))
    server.socket = context.wrap_socket(server.socket, server_side=True)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


# A name with exactly two addresses, as the program's resolver sees it (Qt asks with AI_ADDRCONFIG, so "localhost" has
# both 127.0.0.1 and ::1 only on a machine with IPv6 configured). SPARKY_CA_TEST_HOST names another one, for example a
# container started with --add-host NAME:127.0.0.1 --add-host NAME:127.0.0.2.
name = os.environ.get("SPARKY_CA_TEST_HOST", "localhost")
try:
    found = socket.getaddrinfo(name, None, proto=socket.IPPROTO_TCP, flags=socket.AI_ADDRCONFIG)
except socket.gaierror as error:
    found = []
    print(f"{name}: {error}")
addresses = sorted({info[4][0] for info in found})
if len(addresses) != 2:
    print(f"SKIP {name} has the addresses {addresses} here, not exactly two, so a host with a faulty address cannot be made (set SPARKY_CA_TEST_HOST)")
    sys.exit(0)

with tempfile.TemporaryDirectory(prefix="sparky-ca-addresses-") as temporary:
    os.chdir(temporary)
    root = make_certificate("icp-test")
    first = make_certificate("AC_Certisign_A", "icp-test")
    make_certificate("tls-test")
    make_certificate("tls-issuer", "tls-test")
    make_certificate("server", "tls-issuer", ca=False, san=f"DNS:{name}")
    data = Path("data").resolve()
    (data / "roots").mkdir(parents=True)
    (data / "roots/root.pem").write_bytes(root)
    pin = hashlib.sha256(subprocess.check_output(["openssl", "x509", "-in", "icp-test.pem", "-outform", "DER"])).hexdigest()
    (data / "pins.json").write_text(json.dumps({"roots": [{"file": "root.pem", "sha256": pin}]}))
    output = io.BytesIO()
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("AC_Certisign_A.crt", first)
    bundle = output.getvalue()
    whole = {"/bundle": bundle, "/hash": hashlib.sha512(bundle).hexdigest().encode() + b"  ACcompactado.zip\n"}
    lacking = {"/bundle": bundle}
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain("server.pem", "server.key")

    def update(*served):
        """One update against the name, with SERVED[i] on its i-th address, all on one port."""
        hosts = []
        probe = socket.socket()
        probe.bind(("127.0.0.1", 0))
        port = probe.getsockname()[1]
        probe.close()
        servers = [serve(address, port, files, hosts, context) for address, files in zip(addresses, served)]
        url = f"https://{name}:{port}"
        target = Path("catalogue.json")
        target.unlink(missing_ok=True)
        result = execute([binary, "--data", data, "--catalogue", "none.json", "update", "--output", target, "--tls-ca", Path("tls-test.pem").resolve(),
                          "--tls-issuer", Path("tls-issuer.pem").resolve(), "--bundle-url", url + "/bundle", "--hash-url", url + "/hash"], False)
        for server in servers:
            server.shutdown()
            server.server_close()
        return result, target.exists(), hosts, port

    result, written, hosts, port = update(whole, whole)
    checked(result.returncode == 0 and written and "its address" not in result.stderr, "both addresses serve both files: the update succeeds and nothing is said")

    told = 0
    for served, lacks in (((lacking, whole), addresses[0]), ((whole, lacking), addresses[1])):
        result, written, hosts, port = update(*served)
        checked(result.returncode == 0 and written, f"the address {lacks} lacks the SHA-512 file: the update still succeeds from the other address ({result.stderr.strip()[-200:]})")
        checked(all(host == f"{name}:{port}" for host in hosts), "every request, also one sent to an address, names the host itself")
        if "its address" in result.stderr:
            told += 1
            checked("HTTP 302, a redirect to http://general-page.invalid/repositorio" in result.stderr and "served hash" in result.stderr,
                    f"when the first answer lacked the file, the answer and the address that served it are said: {result.stderr.strip()[-300:]}")
    checked(told >= 1, "in at least one of the two orders the first answer came from the address that lacks the file, and that was said")

    result, written, hosts, port = update(lacking, lacking)
    checked(result.returncode != 0 and not written, "no address serves the SHA-512 file: the update fails and writes nothing")
    checked(f"HTTPS download failed: {name} answered HTTP 302, a redirect to http://general-page.invalid/repositorio" in result.stderr
            and all(f"its address {address} answered HTTP 302" in result.stderr for address in addresses),
            f"the failure names the host's answer and each address's answer, not 'Unknown error': {result.stderr.strip()[-400:]}")
    checked("Unknown error" not in result.stderr, "no 'Unknown error' for an answer the server gave")

print(f"{checks} checks passed")
