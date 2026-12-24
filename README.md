# NexusPad — Manette Virtuelle WebSocket (Mobile → PC)

Prototype de manette virtuelle contrôlable depuis un navigateur mobile (ou PC) via **WebSocket**, traduisant les entrées tactiles en manette **Xbox 360 virtuelle (XInput)** sous Windows pour Steam et les émulateurs[cite: 1, 2, 3, 4, 5, 11, 12, 13, 14].

> **Statut de la démo (`v0.1.0-demo`)** : La chaîne **UI Web → WebSocket → `pc_receiver.py` → `vgamepad` / ViGEmBus → Steam** est validée en temps réel (boutons, gâchettes et joysticks `LS`/`RS`)[cite: 1, 2, 3, 4, 5, 11, 12, 13, 14, 20]. Les modules **JavaFX / Gluon Mobile (JDK 17)** et **ponts matériels consoles (ESP32)** sont en cours d'expérimentation.

---

## Architecture

```text
[Téléphone / Navigateur]  ──HTTP (port 8080)──▶  Serveur statique Python
           │
           └─────── WebSocket (ws://IP:8765) ──────▶ pc_receiver.py
                                                           │
                                                           ▼
                                                  vgamepad + ViGEmBus
                                                           │
                                                           ▼
                                                Steam / Émulateurs PC