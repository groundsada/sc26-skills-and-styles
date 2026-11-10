# Host-rewriting proxy for capturing a signed-in app through `kubectl port-forward` when its ingress is down.
# Browser -> 127.0.0.1:18081 -> (Host rewritten to APP_HOSTNAME) -> 127.0.0.1:UPSTREAM_PORT (the port-forward).
# Strips "; Secure" so the OIDC cookies survive plain http on localhost, and saves the session cookie value
# to ./session.cookie (mode 0600) after you sign in at http://127.0.0.1:18081/login. Never print it.
# Env: APP_HOSTNAME (e.g. app.example.org), COOKIE_NAME, UPSTREAM_PORT (default 18080).
import http.server, http.client, socketserver, os
HOST=os.environ["APP_HOSTNAME"]; CK=os.environ["COOKIE_NAME"]; UP=int(os.environ.get("UPSTREAM_PORT","18080"))
class H(http.server.BaseHTTPRequestHandler):
    protocol_version="HTTP/1.1"
    def _go(self):
        n=int(self.headers.get("Content-Length") or 0); body=self.rfile.read(n) if n else None
        h={k:v for k,v in self.headers.items() if k.lower() not in("host","connection","accept-encoding")}
        h["Host"]=HOST; h["X-Forwarded-Proto"]="https"; h["X-Forwarded-Host"]=HOST
        c=http.client.HTTPConnection("127.0.0.1",UP,timeout=300)
        c.request(self.command,self.path,body=body,headers=h); r=c.getresponse(); data=r.read()
        self.send_response(r.status,r.reason)
        for k,v in r.getheaders():
            if k.lower()=="set-cookie" and v.startswith(CK+"=") and not v.startswith(CK+"=;"):
                fd=os.open("session.cookie",os.O_WRONLY|os.O_CREAT|os.O_TRUNC,0o600); os.write(fd,v.split(";")[0].split("=",1)[1].encode()); os.close(fd)
            if k.lower() in("transfer-encoding","connection","content-length","content-encoding"):continue
            if k.lower()=="set-cookie": v=v.replace("; Secure","")
            self.send_header(k,v)
        self.send_header("Content-Length",str(len(data))); self.end_headers(); self.wfile.write(data)
    do_GET=do_POST=do_HEAD=do_PUT=do_DELETE=_go
    def log_message(self,*a):pass
class S(socketserver.ThreadingMixIn,http.server.HTTPServer):daemon_threads=True
S(("127.0.0.1",18081),H).serve_forever()
