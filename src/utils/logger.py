import logging
from pathlib import Path

def configurar_logs(ruta_log):
    ruta_log = Path(ruta_log)
    ruta_log.parent.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        filename=ruta_log,
        filemode="a",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    return logging.getLogger(__name__)
