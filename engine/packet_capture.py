
import json
import os
import time

from config.settings import EVE_LOG_PATH


def start_sniffer(callback_handler, count=0):
    """
    Read Suricata EVE JSON events continuously
    and pass each event to the callback handler.
    """

    if not os.path.exists(EVE_LOG_PATH):
        raise FileNotFoundError(
            f"Suricata EVE log not found: {EVE_LOG_PATH}"
        )

    print(f"[+] Monitoring Suricata log: {EVE_LOG_PATH}")

    with open(EVE_LOG_PATH, "r") as eve_file:

        # Start at the end to avoid processing historical events.
        eve_file.seek(0, os.SEEK_END)

        current_inode = os.fstat(eve_file.fileno()).st_ino

        while True:
            line = eve_file.readline()

            if line:
                try:
                    event = json.loads(line)

                    # Pass the complete Suricata event to the handler.
                    callback_handler(event)

                except json.JSONDecodeError:
                    print("[!] Invalid JSON event received.")

                except Exception as error:
                    print(f"[!] Event processing error: {error}")

            else:
                time.sleep(0.2)

                # Detect log rotation or replacement.
                try:
                    new_inode = os.stat(EVE_LOG_PATH).st_ino

                    if new_inode != current_inode:
                        eve_file.close()
                        eve_file = open(EVE_LOG_PATH, "r")
                        current_inode = os.fstat(
                            eve_file.fileno()
                        ).st_ino

                except FileNotFoundError:
                    continue
