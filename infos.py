import nmap
import socket
import ssl
import requests
import urllib3
from PySide6.QtGui import QStandardItem, QStandardItemModel
import os
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
def get_resource_path(filename: str) -> str:

    base = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base, filename)

nmap_path = get_resource_path("nmap")
os.chmod(nmap_path, 0o755)
nm = nmap.PortScanner(nmap_search_path=(nmap_path,))

def _node(label: str, children: list = None) -> dict:
    return {"label": str(label), "children": children or []}


def _get_http_info(ip: str, port: int, https: bool = False) -> dict | None:
    proto = "https" if https else "http"
    try:
        r = requests.get(f"{proto}://{ip}:{port}", timeout=2, verify=False, allow_redirects=True)
        title = ""
        low = r.text.lower()
        if "<title>" in low:
            try:
                title = r.text[low.index("<title>") + 7 : low.index("</title>")].strip()[:100]
            except Exception:
                pass
        return {
            "status":     r.status_code,
            "server":     r.headers.get("Server", ""),
            "powered_by": r.headers.get("X-Powered-By", ""),
            "title":      title,
            "redirect":   r.url if r.url != f"{proto}://{ip}:{port}" else "",
        }
    except Exception:
        return None


def _get_cert_info(ip: str, port: int = 443) -> dict | None:
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    try:
        with ctx.wrap_socket(socket.socket(), server_hostname=ip) as s:
            s.settimeout(2)
            s.connect((ip, port))
            cert = s.getpeercert()
            return {
                "subject": dict(x[0] for x in cert.get("subject", [])),
                "issuer":  dict(x[0] for x in cert.get("issuer", [])),
                "expires": cert.get("notAfter", ""),
                "sans":    [v for _, v in cert.get("subjectAltName", [])],
            }
    except Exception:
        return None

def get_infos(ip: str, ports_ouverts: list, infos_queue):
    if len(ports_ouverts)==0:
        return
    try:
        ports_str = ",".join(map(str, ports_ouverts[:200]))

        try:
            nm.scan(
                hosts=ip,
                ports=ports_str if ports_str else "1-1000",
                arguments="-sV -O --osscan-guess --script=banner,http-title,ssh-hostkey",
            )
        except nmap.PortScannerError as e:
            print(f"[get_infos] nmap error: {e}")
            infos_queue.put(None)
            return

        hosts = nm.all_hosts()
        if not hosts:
            infos_queue.put(None)
            return

        host = hosts[0]
        root = _node(f"  {ip}")


        host_node = _node(" Hôte")

        try:
            hostname = socket.gethostbyaddr(ip)[0]
            host_node["children"].append(_node(f"Hostname     : {hostname}"))
        except Exception:
            pass

        for h in nm[host].get("hostnames", []):
            if h.get("name"):
                host_node["children"].append(_node(f"DNS ({h.get('type','')}) : {h['name']}"))

        for addr_type, addr_val in nm[host].get("addresses", {}).items():
            host_node["children"].append(_node(f"{addr_type.upper():<12} : {addr_val}"))

        for mac, vendor in nm[host].get("vendor", {}).items():
            host_node["children"].append(_node(f"Fabricant    : {vendor}  [{mac}]"))

        status = nm[host].get("status", {})
        if status:
            host_node["children"].append(
                _node(f"État         : {status.get('state','')}  ({status.get('reason','')})")
            )

        uptime = nm[host].get("uptime", {})
        if uptime.get("seconds"):
            secs  = int(uptime["seconds"])
            host_node["children"].append(_node(f"Uptime       : {secs//3600}h {(secs%3600)//60}m"))

        os_matches = nm[host].get("osmatch", [])
        if os_matches:
            os_node = _node(" OS détecté")
            for match in os_matches[:3]:
                os_item = _node(f"{match['name']}  ({match['accuracy']}%)")
                for cls in match.get("osclass", []):
                    os_item["children"].append(_node(
                        f"{cls.get('osfamily','')} {cls.get('osgen','')} "
                        f"— {cls.get('vendor','')}  [CPE: {cls.get('cpe',[''])[0]}]"
                    ))
                os_node["children"].append(os_item)
            host_node["children"].append(os_node)

        root["children"].append(host_node)


        for proto in nm[host].all_protocols():
            for port, info in sorted(nm[host][proto].items()):
                name    = info.get("name", "")
                product = info.get("product", "")
                version = info.get("version", "")
                state   = info.get("state", "")

                label = f"{'' if state == 'open' else ''}  {proto}/{port}"
                if name:    label += f"  — {name}"
                if product: label += f"  — {product}"
                if version: label += f" {version}"

                port_node = _node(label)

                if info.get("extrainfo"):
                    port_node["children"].append(_node(f"Info      : {info['extrainfo']}"))
                if info.get("cpe"):
                    port_node["children"].append(_node(f"CPE       : {info['cpe']}"))
                if info.get("conf"):
                    port_node["children"].append(_node(f"Confiance : {info['conf']}/10"))

                if "script" in info:
                    scripts_node = _node(" Scripts nmap")
                    for sname, sout in info["script"].items():
                        s_item = _node(sname)
                        for line in sout.strip().splitlines()[:5]:
                            s_item["children"].append(_node(line.strip()))
                        scripts_node["children"].append(s_item)
                    port_node["children"].append(scripts_node)

                is_http  = name in ("http", "http-alt", "http-proxy") or port in (80, 8080, 8000, 8008)
                is_https = name in ("https", "ssl/http", "ssl/https") or port in (443, 8443, 4443)

                if is_http or is_https:
                    http = _get_http_info(ip, port, https=is_https)
                    if http:
                        http_node = _node(f"{'HTTPS' if is_https else 'HTTP'}")
                        http_node["children"].append(_node(f"Status     : {http['status']}"))
                        if http["title"]:    http_node["children"].append(_node(f"Titre      : {http['title']}"))
                        if http["server"]:   http_node["children"].append(_node(f"Serveur    : {http['server']}"))
                        if http["powered_by"]: http_node["children"].append(_node(f"Techno     : {http['powered_by']}"))
                        if http["redirect"]: http_node["children"].append(_node(f"Redirect   : {http['redirect']}"))
                        port_node["children"].append(http_node)

                if is_https:
                    cert = _get_cert_info(ip, port)
                    if cert:
                        cert_node = _node(" Certificat SSL")
                        if cert["subject"].get("commonName"):
                            cert_node["children"].append(_node(f"CN       : {cert['subject']['commonName']}"))
                        org = cert["issuer"].get("organizationName", "")
                        if org:          cert_node["children"].append(_node(f"Émetteur : {org}"))
                        if cert["expires"]: cert_node["children"].append(_node(f"Expire   : {cert['expires']}"))
                        if cert["sans"]: cert_node["children"].append(_node(f"SANs     : {', '.join(cert['sans'][:6])}"))
                        port_node["children"].append(cert_node)

                root["children"].append(port_node)

        infos_queue.put(root)
    except Exception as e:
        print(f"[get_infos] erreur : {e}")
        infos_queue.put(None)



def _item(text: str) -> QStandardItem:
    i = QStandardItem(str(text))
    i.setEditable(False)
    return i


def _build_qt_item(node: dict) -> QStandardItem:

    item = _item(node["label"])
    for child in node.get("children", []):
        item.appendRow(_build_qt_item(child))
    return item


def remplir_info(window, root_node: dict):

    if root_node is None:
        window.ui.message.setText("⚠ Nmap : aucune information disponible.")
        return

    model = QStandardItemModel()
    model.appendRow(_build_qt_item(root_node))

    tree = window.ui.treeView
    tree.setHeaderHidden(True)
    tree.setModel(model)
    tree.expand(model.index(0, 0))        #