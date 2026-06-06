import ctypes
import os
import threading
import queue
import time
import socket
from infos import *
from PySide6.QtWidgets import QTableWidgetItem
from PySide6.QtCore import QTimer
from check import *

infos_queue = queue.Queue()
debut_operation = 0


def resultats(debut, fin, ip, q, lib, timeout):
    ptr = lib.fonction(debut, fin, ip.encode(), timeout)
    tab = [ptr[i] for i in range(fin - debut)]
    if len(tab) == 0:
        return
    i = 0
    while ptr[i] != -1:
        q.put(ptr[i])
        i += 1
    lib.freeing(ptr)


def get_banners(host, ports, lib):
    """Récupère les banners en vérifiant le flag d'arrêt entre chaque port."""
    res = dict()
    for i in ports:
        # Arrêt anticipé si demandé
        if lib.get_stop_flag():
            break
        try:
            s = socket.socket()
            s.settimeout(0.2)
            s.connect((host, i))
            banner = s.recv(1024).decode(errors="ignore").strip()
            s.close()
            res[i] = banner
        except Exception:
            continue
    return res


def remplissage(ports_ouverts, banners, window):
    for i in ports_ouverts:
        row = window.ui.tableWidget.rowCount()
        window.ui.tableWidget.insertRow(row)
        window.ui.tableWidget.setItem(row, 0, QTableWidgetItem(f"{i}"))
        try:
            service = socket.getservbyport(i)
        except Exception:
            service = "Inconnu"
        window.ui.tableWidget.setItem(row, 1, QTableWidgetItem(service))
        window.ui.tableWidget.setItem(row, 2, QTableWidgetItem("Ouvert"))
        window.ui.tableWidget.setItem(
            row, 3,
            QTableWidgetItem(banners.get(i, "Unavailable"))
        )


def _scan_worker(port_debut, port_fin, ip, timeout_text, lib, result_queue):
    timeout_map = {"0.05s": 50000, "0.1s": 100000, "0.2s": 200000, "0.5s": 500000}
    timeout = timeout_map.get(timeout_text, 100000)

    nbr_threads = 75 if (port_fin - port_debut) <= 2000 else 500
    port_per_threads = max(1, (port_fin - port_debut) // nbr_threads)

    q = queue.Queue()
    threads = []
    for i in range(nbr_threads):
        debut = port_debut + i * port_per_threads
        fin = port_debut + (i + 1) * port_per_threads
        threads.append(threading.Thread(
            target=resultats,
            args=(debut, fin, ip, q, lib, timeout),
            daemon=True
        ))
    for t in threads:
        t.start()
    for t in threads:
        t.join()


    if lib.get_stop_flag():
        result_queue.put(None)
        return

    ports_ouverts = sorted(list(q.queue))
    banners = get_banners(ip, ports_ouverts, lib)
    result_queue.put((ports_ouverts, banners))


def commencer(window):
    if window.ui.commencer.text() == "Arrêter":

        window.lib.set_stop_flag(1)
        window.stopped = 1
        duration = time.time() - window.debut_operation
        window.ui.message.setText(
            f"Opération arrêtée, temps écoulé : {duration:.5f}s"
        )
        window.ui.commencer.setText("Commencer le scan")
        return

    window.stopped = 0

    if checkup(window) == 0:
        window.ui.message.setText(
            "Une erreur est survenue, vérifiez dans les Messages généraux"
        )
        return


    try:
        ip = socket.gethostbyname(window.ui.nom_de_domaine.text())
    except Exception:
        checkup(window)
        return


    dossier = os.path.dirname(os.path.abspath(__file__))
    lib = ctypes.CDLL(os.path.join(dossier, "scanner.so"))
    lib.fonction.restype = ctypes.POINTER(ctypes.c_int)
    lib.fonction.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_char_p, ctypes.c_int]
    lib.set_stop_flag.argtypes = [ctypes.c_int]
    lib.set_stop_flag.restype = None
    lib.get_stop_flag.argtypes = []
    lib.get_stop_flag.restype = ctypes.c_int
    lib.freeing.argtypes = [ctypes.POINTER(ctypes.c_int)]
    lib.freeing.restype = None


    lib.set_stop_flag(0)
    window.lib = lib


    result_queue = queue.Queue()
    window._result_queue = result_queue
    while not infos_queue.empty():
        infos_queue.get_nowait()

    window.debut_operation = time.time()
    window.ui.commencer.setText("Arrêter")
    window.ui.tableWidget.setRowCount(0)
    window.ui.message.setText("Scan en cours...")

    port_debut = window.ui.debut.value()
    port_fin   = window.ui.fin.value()
    timeout_text = window.ui.t_out.currentText()

    t = threading.Thread(
        target=_scan_worker,
        args=(port_debut, port_fin, ip, timeout_text, lib, result_queue),
        daemon=True
    )
    t.start()

    timer = QTimer(window)

    def check():
        if not result_queue.empty():
            timer.stop()
            result = result_queue.get()

            if result is None or window.stopped:
                # Scan arrêté — ne rien afficher
                lib.set_stop_flag(0)
                window.ui.commencer.setText("Commencer le scan")
                return

            ports_ouverts, banners = result
            remplissage(ports_ouverts, banners, window)

            threading.Thread(
                target=get_infos,
                args=(ip, ports_ouverts, infos_queue),
                daemon=True
            ).start()

            timer2 = QTimer(window)

            def check_infos():
                if not infos_queue.empty():
                    timer2.stop()
                    data = infos_queue.get()
                    remplir_info(window, data)
                    duration = time.time() - window.debut_operation
                    window.ui.message.setText(
                        f"Opération terminée en {duration:.5f}s"
                    )
                    checkup(window)
                    window.ui.commencer.setText("Commencer le scan")

            timer2.timeout.connect(check_infos)
            timer2.start(200)

    timer.timeout.connect(check)
    timer.start(100)